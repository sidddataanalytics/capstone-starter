# 10 — Viva practice questions

> **What this page is for.** Thirty questions an examiner could ask
> about a retrieval (RAG) or agent capstone, for practice. They are
> generic: the brief and your own design decide which apply. Skip the
> ones that do not fit your project.
>
> **How to use it.** Each question has a short note on *what a good
> answer covers*. The note is a checklist, not the answer. Write your
> own answer under each question, using numbers and decisions from your
> own project. Examiners can tell a learned answer from one that comes
> from doing the work.
>
> AS400 analogy: a walkthrough with the quality team before go-live,
> where you explain why each program does what it does. Alteryx
> analogy: being asked to explain every tool on your canvas and why it
> is there.

Where an answer depends on a decision, point to the ADR in `docs/adr/`.
Where it depends on a result, point to `02_evaluation_plan.md`.

## Problem and design

**Q1. What problem does your system solve, and for whom?**
*A good answer covers:* a named type of user, what they do today
without the system, and one measurable success criterion from
`00_brief.md`.

My answer: [MY ANSWER]

**Q2. Why use Generative or Agentic AI here instead of a report, a
rule or a plain search?**
*A good answer covers:* what the simpler option cannot do, such as
plain-language questions or combining several sources, and an honest
note on where the simpler option would be good enough.

My answer: [MY ANSWER]

**Q3. Walk me through your architecture in one minute.**
*A good answer covers:* the path from input to output, which parts use
a language model and which are ordinary code, and where each main
decision is recorded.

My answer: [MY ANSWER]

**Q4. Why did you choose retrieval instead of fine-tuning the model?**
*A good answer covers:* what each approach changes (the model's
knowledge versus the information it is given), cost, how easily data
can be updated, and whether sources can be cited. Say what would make
fine-tuning the better choice.

My answer: [MY ANSWER]

**Q5. If you used an agent, why? What would break with a fixed
pipeline?**
*A good answer covers:* which decisions the agent makes at run time,
why they cannot be fixed in advance, and how you limit the steps or
tools it can use.

My answer: [MY ANSWER]

## Data and licensing

**Q6. Where does your data come from, and are you allowed to use it?**
*A good answer covers:* each source, its licence or terms of use, and
how you checked it. If synthetic, say how it was generated.

My answer: [MY ANSWER]

**Q7. Does your data contain personal or sensitive information? How
do you know?**
*A good answer covers:* how you checked, what you removed or masked,
and what you would do if such data appeared later.

My answer: [MY ANSWER]

**Q8. How would you keep the data up to date?**
*A good answer covers:* how often sources change, how new or changed
documents are re-processed, and how old versions are removed from the
index.

My answer: [MY ANSWER]

## Chunking and retrieval

**Q9. How did you split documents into chunks, and why that size?**
*A good answer covers:* the method (fixed size, by heading, by
sentence), chunk size and overlap, and the evidence that led to the
choice, ideally a comparison on your test set.

My answer: [MY ANSWER]

**Q10. What goes wrong if chunks are too small or too large?**
*A good answer covers:* small chunks lose context; large chunks dilute
relevance and use more tokens. Give an example from your own data.

My answer: [MY ANSWER]

**Q11. Which embedding model did you choose, and why?**
*A good answer covers:* the options you compared, quality on your test
set, cost, speed, whether it runs locally or as a service, and language
or domain fit.

My answer: [MY ANSWER]

**Q12. Did you use keyword search, vector search or both? Why?**
*A good answer covers:* what each finds well (exact codes and names
versus meaning), how results are combined, and whether the combination
measurably helped.

My answer: [MY ANSWER]

**Q13. How many chunks do you pass to the model, and how did you pick
that number?**
*A good answer covers:* the trade-off between missing the answer and
adding noise or cost, and the test result behind your choice.

My answer: [MY ANSWER]

**Q14. What happens when the answer is not in your documents?**
*A good answer covers:* how the system detects this, what the user
sees, and how often it refuses correctly in your test results.

My answer: [MY ANSWER]

## Evaluation

**Q15. How do you know your system works?**
*A good answer covers:* a fixed test set written before tuning, the
metrics you chose, the scores you got, and the threshold you set as
"good enough".

My answer: [MY ANSWER]

**Q16. How did you build your test questions, and how many are there?**
*A good answer covers:* who wrote them, the mix of easy, hard and
"should refuse" cases, and why the number is enough for your purpose.

My answer: [MY ANSWER]

**Q17. How do you measure retrieval separately from the final answer?**
*A good answer covers:* a retrieval metric such as hit rate, an answer
metric such as correctness or faithfulness, and why a failure can come
from either stage.

My answer: [MY ANSWER]

**Q18. If you used a language model to grade answers, why trust it?**
*A good answer covers:* how you checked it against human scores on a
sample, where it disagreed, and its known biases.

My answer: [MY ANSWER]

**Q19. Model output varies from run to run. How did you handle that
in evaluation?**
*A good answer covers:* settings that reduce variation, running the
test set more than once, and reporting a range or average instead of
one lucky run.

My answer: [MY ANSWER]

**Q20. What is the weakest part of your system, by your own numbers?**
*A good answer covers:* the lowest metric or most common failure type,
its cause, and what you would change first.

My answer: [MY ANSWER]

## Hallucination and guardrails

**Q21. What is a hallucination, and how do you reduce it?**
*A good answer covers:* a plain definition, the steps you took
(answer only from sources, citations, refusal), and how you measured
the remaining rate.

My answer: [MY ANSWER]

**Q22. How can a user tell whether an answer is trustworthy?**
*A good answer covers:* sources shown with each answer, how a user can
check them, and any confidence signal or warning you display.

My answer: [MY ANSWER]

**Q23. What guardrails do you have, and what does each one stop?**
*A good answer covers:* input checks, output checks and tool limits,
each linked to a risk in `03_risk_register.md`, plus one thing they
do not stop.

My answer: [MY ANSWER]

**Q24. What is prompt injection, and is your system exposed to it?**
*A good answer covers:* a plain definition, including instructions
hidden in documents, where your system reads untrusted text, and what
limits the damage.

My answer: [MY ANSWER]

**Q25. If your agent can call tools, what stops it doing something
harmful?**
*A good answer covers:* which tools exist, read-only versus write
access, step limits, and where a human must approve.

My answer: [MY ANSWER]

## Cost and operations

**Q26. What does one question cost, and what would 1,000 users a day
cost?**
*A good answer covers:* tokens per call, number of calls per question,
the price used and its date, and the arithmetic from `04_cost_model.md`.

My answer: [MY ANSWER]

**Q27. How would you reduce cost without losing much quality?**
*A good answer covers:* options such as a smaller model, fewer or
shorter chunks, or caching repeated questions, and how you would check
quality afterwards.

My answer: [MY ANSWER]

**Q28. How fast is it, and is that fast enough?**
*A good answer covers:* typical and slowest reply time from your tests,
where the time goes, and what the user needs.

My answer: [MY ANSWER]

## Responsible AI and reflection

**Q29. Who could be harmed if your system is wrong, and how do you
protect them?**
*A good answer covers:* the realistic harms, human review where it
matters, stated limits shown to users, and links to
`05_responsible_ai.md`.

My answer: [MY ANSWER]

**Q30. What would you do differently if you started again?**
*A good answer covers:* one or two specific decisions, what you learned
that changed your view, and evidence from your results. Avoid a generic
"more time" answer.

My answer: [MY ANSWER]
