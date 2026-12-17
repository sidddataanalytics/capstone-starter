# 05 — Responsible AI checklist

> **What this page is for.** Evidence that the system is used fairly,
> lawfully and honestly. Tick an item only when you can point to the
> evidence (a file, a test, a commit). An unticked item with an honest
> note is better than a tick you cannot back up.
>
> AS400 analogy: the audit checklist before a system goes live: who can
> see the data, who signs off, what the controls are.

## 1. Data sources

Every source must be public or licensed for this use, or synthetic.

| Source | Public, licensed or synthetic? | Licence | Link or origin | Checked on |
|--------|--------------------------------|---------|----------------|------------|
| [SOURCE NAME] | [PUBLIC / LICENSED / SYNTHETIC] | [LICENCE] | [LINK] | [DATE] |

- [ ] Every source above is public, licensed or synthetic. Evidence: [EVIDENCE]
- [ ] No personal data, employer data or confidential data is used. Evidence: [EVIDENCE]

## 2. Human review

- [ ] A person reviews [WHICH OUTPUTS] before they are acted on.
- [ ] The interface or report says that answers are AI-generated.
- [ ] There is a way to report a wrong answer: [HOW]

## 3. Explainability

- [ ] Every answer returns its sources (`ask()` reply has `"sources"`).
- [ ] A reader can follow a source back to the original document.
- [ ] Design choices are recorded in `docs/adr/`.

## 4. Limits stated

- [ ] The README or report lists what the system cannot do: [KNOWN LIMITS]
- [ ] Known failure cases from `02_evaluation_plan.md` are written down.
- [ ] Fairness: [GROUPS OR CASES THAT MIGHT BE SERVED WORSE, AND WHAT WAS CHECKED]

Prompts for thinking:
- If a user acts on a wrong answer, what is the worst outcome, and who carries it?
- Would you be comfortable if the source documents' authors saw how you use them?
