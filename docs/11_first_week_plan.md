# 11 — First-week plan

> **What this page is for.** A day-by-day plan for the first 7 days
> after the capstone brief is published. It turns the other documents
> in `docs/` into a sequence, so the first week ends with a chosen
> topic, a thin working system and a plan, not just notes.
>
> **The brief comes first.** If the brief's deadlines, deliverables or
> rules differ from this plan, follow the brief and change the plan.
>
> AS400 analogy: the first week of a project plan, from signed-off
> specification to a first program that compiles and runs on test data.
> Alteryx analogy: getting one simple workflow to run from input to
> output before you add tools to the canvas.

Brief published on: [DATE]. Day 7 falls on: [DATE].
Hours I can give each day: [HOURS PER DAY].

## Day by day

### Day 1: Read the brief and fill in the project brief

- **Goal:** understand exactly what is asked, and write it down in
  your own words.
- **Files to touch:** `docs/00_brief.md`.
- **Done when:** every mandatory item in the brief is listed, and every
  question you could not answer is written in section 6, "Open
  questions for the course team".
- **Usual trap:** adding requirements the brief does not ask for, or
  skimming the marking scheme. Read it twice: it tells you where the
  marks are.

My notes: [NOTES]

### Day 2: Pick a topic

- **Goal:** choose one topic, using the rubric, in one sitting.
- **Files to touch:** `docs/08_topic_shortlist.md`, then the problem
  and users sections of `docs/00_brief.md`.
- **Done when:** the brief's mandatory items have been checked first,
  each candidate is scored, and one is chosen with a sentence saying
  why.
- **Usual trap:** picking the most impressive idea instead of the one
  that is easy to evaluate and demo, or spending several days deciding.

My notes: [NOTES]

### Day 3: Sketch the architecture and write the first ADR

- **Goal:** a boxes-and-arrows picture of the system, and the first
  significant decision recorded.
- **Files to touch:** `docs/01_architecture.md`, and a new ADR copied
  from `docs/adr/template.md`, such as
  `docs/adr/[NNNN]-choose-capstone-topic.md`.
- **Done when:** every component has one line saying what it does, the
  diagram matches the table, and at least one ADR records a decision
  with the options you considered.
- **Usual trap:** designing for scale or adding every component you
  have learned about. Draw only what the chosen topic needs this week.

My notes: [NOTES]

### Day 4: Build the smallest end-to-end slice

- **Goal:** one input goes all the way through the system and produces
  an output, even if the result is poor.
- **Files to touch:** `src/capstone/api.py`, `src/capstone/config.py`
  and their tests in `tests/`.
- **Done when:** one real example runs from start to finish, and you
  can show it in a terminal. For example: [ONE EXAMPLE INPUT].
- **Usual trap:** perfecting one part, such as chunking or the prompt,
  before the whole chain works. Thin and complete beats polished and
  half-built.

My notes: [NOTES]

### Day 5: Write the evaluation set

- **Goal:** a fixed set of test questions, with expected answers,
  written before you tune anything.
- **Files to touch:** `docs/02_evaluation_plan.md`.
- **Done when:** the set has [NUMBER OF QUESTIONS] questions, mixes
  easy, hard and "should refuse" cases, and the day-4 slice has been
  run against it once, with the scores written down as a baseline.
- **Usual trap:** writing questions you already know the system
  answers well. Include questions you expect it to fail.

My notes: [NOTES]

### Day 6: Risks, cost and responsible-AI notes

- **Goal:** a first pass at what could go wrong, what it will cost and
  who could be affected.
- **Files to touch:** `docs/03_risk_register.md`,
  `docs/04_cost_model.md`, `docs/05_responsible_ai.md`.
- **Done when:** each risk has a likelihood, an impact and a
  mitigation, the cost model has a per-question estimate from your
  day-4 runs, and the data sources and their licences are listed.
- **Usual trap:** copying generic risks without linking them to your
  own system, or leaving cost until the end.

My notes: [NOTES]

### Day 7: Draft the demo script and review progress

- **Goal:** a first demo plan, and an honest look at the week.
- **Files to touch:** `docs/09_demo_script.md` or
  `docs/06_demo_script.md`, depending on the demo length;
  `docs/evidence_log.md`.
- **Done when:** the demo script names the inputs you would show, the
  evidence log has a row for this week with a link to a commit, and
  you have listed the top three tasks for next week.
- **Usual trap:** skipping the review. Look at what slipped and why,
  and adjust next week's plan to fit.

Top three tasks for next week:
1. [TASK 1]
2. [TASK 2]
3. [TASK 3]

## If the brief says X

Ideas for how the plan might change. Check each against the exact
wording of the brief.

| If the brief says... | What changes in this plan |
|----------------------|---------------------------|
| A specific stack, model or framework is required | Write it into `00_brief.md` constraints on day 1. Record it in an ADR on day 3 as a given, not a choice. Check on day 4 that you can install and run it. |
| A dataset is given | Day 2 becomes shorter: score only topics that use that dataset. On day 1, note the dataset's licence and any rules on using it. |
| You must find your own data | Add time on day 2 to confirm a public or synthetic source and its licence before choosing a topic. |
| A team is allowed or required | On day 1, agree roles and how you will share the repository. Split days 4 to 6 between people, and keep one shared evaluation set. Record who decided what in each ADR. |
| A topic is assigned | Skip most of day 2. Use the time to check the assigned topic against the rubric, so you know its weak spots early. |
| The deadline is shorter than expected | Merge days 6 and 7, and keep day 4 and day 5: a working slice and an evaluation set matter most. |
| A specific demo length or format is required | Use that length on day 7, and choose `06` or `09` to match it. |
| A written report is required | Start a skeleton in `docs/07_report_outline.md` on day 7, linking to the other documents. |
| [OTHER ITEM FROM THE BRIEF] | [WHAT CHANGES] |
