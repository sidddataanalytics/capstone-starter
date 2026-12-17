# 01 — Architecture

> **What this page is for.** A picture and a table of the parts of the
> system and how data flows between them. AS400 analogy: the system
> flowchart showing which programs read and write which files. Alteryx
> analogy: the canvas of tools and the connections between them.
>
> Keep it at "boxes and arrows" level. Every significant choice (which
> model, which vector store, which framework) gets its own ADR in
> `docs/adr/`, and this page links to it.

## 1. Components

| Component | Responsibility | Technology | Decided in |
|-----------|----------------|------------|------------|
| API layer (`src/capstone/api.py`) | Accepts a question, returns answer and sources | Plain Python functions for now | [ADR NUMBER] |
| Settings (`src/capstone/config.py`) | Reads settings passed in by the caller | Python standard library | [ADR NUMBER] |
| [COMPONENT, E.G. DOCUMENT LOADER] | [RESPONSIBILITY] | [TECHNOLOGY] | [ADR NUMBER] |
| [COMPONENT, E.G. RETRIEVER] | [RESPONSIBILITY] | [TECHNOLOGY] | [ADR NUMBER] |
| [COMPONENT, E.G. LANGUAGE MODEL] | [RESPONSIBILITY] | [TECHNOLOGY] | [ADR NUMBER] |

Delete the example rows the brief does not need. Not every capstone is
retrieval-based (RAG); the brief decides.

## 2. Diagram

GitHub draws this Mermaid diagram automatically. Rename the boxes to
match the table above.

```mermaid
flowchart LR
    U["[USER]"] --> A["API layer"]
    A --> C1["[COMPONENT 1]"]
    C1 --> C2["[COMPONENT 2]"]
    C2 --> A
    A --> U
```

## 3. Web framework: not chosen yet

`api.py` is plain Python functions with no web framework. Choosing one
(for example FastAPI or Flask), or deciding none is needed, is an
architecture decision: record it as an ADR using `docs/adr/template.md`
before adding the dependency.

## 4. Data flow in words

1. [STEP 1]
2. [STEP 2]

Prompts for thinking:
- Where can the system go wrong at each step, and how would you see it?
- Which step costs money per call? (See `04_cost_model.md`.)
- Which step would you swap first if a vendor changed price or terms?
