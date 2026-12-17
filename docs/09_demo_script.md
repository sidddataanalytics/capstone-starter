# 09 — Five-minute demo script

> **What this page is for.** A short, fixed script for a 5-minute
> capstone demo. It sits alongside `06_demo_script.md`: use that page to
> plan a longer, step-by-step demo with fallbacks, and this page when
> the slot is short. If the brief gives a different length or format,
> follow the brief.
>
> AS400 analogy: a run book for an operator. You write down every step
> in advance so that on the day you follow the script and nothing
> depends on memory. Alteryx analogy: showing a finished workflow to a
> stakeholder by running two or three prepared inputs, not building it
> live.

Demo length: [DEMO LENGTH FROM THE BRIEF]. Audience: [AUDIENCE].

## Time plan

| Part | Time | Section below |
|------|------|---------------|
| Problem | 0:00 – 0:45 | 1 |
| Architecture in one sentence | 0:45 – 1:15 | 2 |
| Live demo | 1:15 – 3:30 | 3 |
| One failure case, shown honestly | 3:30 – 4:15 | 4 |
| What I would do next | 4:15 – 5:00 | 5 |

Adjust the times if needed, but keep the total within the slot. The
live demo should take the most time.

## 1. Problem (about 45 seconds)

[PROBLEM IN TWO SENTENCES: WHO HAS IT, AND WHAT IT COSTS THEM TODAY]

Prompts for thinking:
- Could someone outside your field understand the problem in one go?
- Which success criterion from `00_brief.md` will the demo prove?
  [SUCCESS CRITERION SHOWN]

## 2. Architecture in one sentence (about 30 seconds)

[ONE SENTENCE: INPUT, THE MAIN STEPS, OUTPUT]

Example shape, not a recommendation: "A question goes in; the system
finds the most relevant passages from [SOURCE], the model writes an
answer using only those passages, and the reply shows its sources."

Prompts for thinking:
- Can you point to each part of the sentence on the diagram in
  `01_architecture.md`?
- Did you say which part is the AI and which part is ordinary code?

## 3. Live demo steps (about 2 minutes 15 seconds)

Use two or three prepared inputs, not ones you make up on the spot.
Take each from your test set in `02_evaluation_plan.md`, so you know
what the right answer is.

| Step | What I type or click | What the audience should notice | Fallback if it fails live |
|------|----------------------|---------------------------------|---------------------------|
| 1 | [INPUT 1, AN EASY CASE] | [WHAT TO NOTICE, E.G. THE SOURCES SHOWN] | [SCREENSHOT OR RECORDING] |
| 2 | [INPUT 2, A HARDER CASE] | [WHAT TO NOTICE] | [FALLBACK] |
| 3 | [INPUT 3, OPTIONAL: COST, TIME OR AN AGENT STEP] | [WHAT TO NOTICE] | [FALLBACK] |

Prompts for thinking:
- What will you say while the model is thinking? Silence feels long.
- Is the text large enough to read on a shared screen?
- Can you show one evaluation number, such as [METRIC] = [VALUE], in
  a single sentence?

## 4. One failure case, shown honestly (about 45 seconds)

Show one case where the system gets it wrong, or correctly refuses.
Examiners usually trust a demo more when you show its limits before
they find them.

- Input: [INPUT THAT FAILS OR IS REFUSED]
- What happens: [WHAT THE SYSTEM DOES]
- Why it happens: [CAUSE, E.G. THE ANSWER IS NOT IN THE SOURCES]
- What protects the user: [GUARDRAIL, REFUSAL OR HUMAN REVIEW]

Prompts for thinking:
- Does this failure appear in `03_risk_register.md`? If not, add it.
- Is it a real failure from your test results, not a staged one?

## 5. What I would do next (about 45 seconds)

Name two or three next steps, each tied to something you measured.

1. [NEXT STEP 1, AND THE RESULT THAT POINTS TO IT]
2. [NEXT STEP 2]
3. [NEXT STEP 3, OPTIONAL]

Prompts for thinking:
- Which single change would most improve your weakest metric?
- What would have to change before real users could rely on it?

## Before the demo

- [ ] Rehearsed end to end at least [NUMBER] times; best time [TIME].
- [ ] Every input in section 3 tried on the day, with results noted.
- [ ] Fallback screenshots or a recording saved at [LOCATION].
- [ ] No secrets on screen: terminal history, `.env`, browser tabs.
- [ ] Only public or synthetic data on screen.
