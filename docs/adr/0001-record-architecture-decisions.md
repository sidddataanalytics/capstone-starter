# ADR 0001: Record architecture decisions

> This is a worked example of `template.md`. The decision is already
> made for you by the template; fill in the two placeholders when you
> adopt it.

- **Status:** Accepted
- **Date:** [DATE YOU CREATED THE REPOSITORY, YYYY-MM-DD]
- **Decider:** [YOUR NAME OR ROLE]

## Context

A capstone involves many choices: which model, whether to use
retrieval, which vector store, which web framework, how to evaluate.
Weeks later it is hard to remember why a choice was made, and the
report and the viva will ask. On AS400 projects this knowledge often
lived in people's heads or in comments at the top of a source member;
when those people moved on, it was lost.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| No written record | No effort now | Reasons forgotten; hard to defend in the report |
| One long design document | Everything in one place | Gets out of date; history of changes is lost |
| One short ADR per decision, in the repository | Small, dated, versioned with the code; easy to link from the report | Needs the habit of writing one |

## Decision

We record each significant decision as a short Architecture Decision
Record in `docs/adr/`, numbered in order, using `template.md`.
"Significant" means: it adds a dependency or service, it is costly to
reverse, or it affects a risk in `03_risk_register.md`.

## Consequences

- Each ADR is reviewed in the same pull request as the change it describes.
- `01_architecture.md` links to the ADR for each component.
- The first expected ADRs are the choice of model provider and whether to
  use a web framework for `api.py`.
