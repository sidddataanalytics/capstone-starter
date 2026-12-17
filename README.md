# capstone-starter

A reusable **starter template** for a capstone project in a Generative
and Agentic AI certification. It gives you the planning documents, a
tiny code skeleton, tests and CI on day one, so you spend the capstone
on the problem rather than on setup.

> **The capstone brief decides what stays.** This template was written
> before the brief was known, so it is deliberately generic. Anything
> that depends on the brief is a placeholder in `[SQUARE BRACKETS]`.
> When the brief arrives, keep what it asks for, delete what it does
> not, and do not treat anything here as a requirement.

## What is in it

| Path | What it holds |
|------|---------------|
| `docs/00_brief.md` | Problem, users, success criteria, constraints. Start here. |
| `docs/01_architecture.md` | Component table and a Mermaid diagram skeleton. |
| `docs/02_evaluation_plan.md` | Test questions, metrics (hit rate, answer correctness...), thresholds, results log. |
| `docs/03_risk_register.md` | Generic risks to rate: privacy, hallucination, prompt injection, licensing, cost, lock-in. |
| `docs/04_cost_model.md` | Calls x tokens x price, with clearly fictional example numbers. |
| `docs/05_responsible_ai.md` | Checklist: data sources, human review, explainability, stated limits. |
| `docs/06_demo_script.md` | A timed demo plan with fallbacks. |
| `docs/07_report_outline.md` | Skeleton of the final report, built from the other docs. |
| `docs/evidence_log.md` | Weekly log: what you built, which course topic it shows, link to the commit. |
| `docs/adr/` | Architecture Decision Records: `template.md` and a worked example, `0001`. |
| `src/capstone/api.py` | `health()` and `ask(payload)`: empty stubs for you to write. |
| `src/capstone/config.py` | `load_settings(env)`: an empty stub for you to write. |
| `tests/` | Tests for the stubs (fail for now) and for the template files (pass). |
| `Dockerfile`, `docker-compose.yml` | Run the tests inside a container. |
| `.github/workflows/tests.yml` | Runs the tests on GitHub for every push and pull request. |
| `pyproject.toml`, `requirements.txt` | Project settings; the only tool installed is `pytest`. |
| `.env.example`, `SECURITY.md` | Setting names (no values) and the two security rules. |

## How to use this template

1. On GitHub, open this repository and click **Use this template** →
   **Create a new repository**. Give it your capstone's name and make it
   private if the course allows. (The button appears only once the
   repository owner has ticked *Settings → General → Template
   repository*.)
2. Clone your new repository in WSL and set it up (next sections).
3. Replace the `[PLACEHOLDERS]`, starting with `docs/00_brief.md`.
4. When a document is completely filled in, add its path to `FINISHED`
   in `tests/test_template_files.py` (explained below).

## Concepts in plain language

- **Template repository.** A repository GitHub copies to start a new
  one, without its history. Alteryx analogy: a saved workflow you open
  and "Save As" for each new job.
- **Stub.** A function with the right name and inputs whose body only
  says "not written yet" (`raise NotImplementedError`). AS400 analogy:
  a program shell that compiles and has its `*ENTRY PLIST`, but no logic.
- **Test.** A small program that calls your function and checks the
  answer. A failing test is a to-do item, not a mistake on your part.
  AS400 analogy: a test deck with expected results, run after each change.
- **CI (continuous integration).** GitHub runs the tests automatically
  on every push. AS400 analogy: a job-scheduler entry that runs the test
  deck after every promotion and sends you the spool file.
- **Container (Docker).** A sealed box with its own Python and packages,
  so the tests behave the same on any machine. AS400 analogy: a
  dedicated subsystem with its own library list.
- **ADR (architecture decision record).** A one-page note of a design
  decision and why it was made.

## Setup on WSL 2 Ubuntu

Run these in the Ubuntu terminal (or the VS Code terminal connected to
WSL). Replace `[YOUR-REPOSITORY-URL]` with your new repository's address.

```bash
sudo apt update
```

```bash
sudo apt install python3-venv python3-pip git
```

```bash
git clone [YOUR-REPOSITORY-URL]
```

Go into the folder git created (it has your repository's name). Then
create a virtual environment, a private set of packages for this project
only (AS400 analogy: a library list just for this job):

```bash
python3 -m venv .venv
```

Switch it on. Do this in every new terminal; your prompt then starts with `(.venv)`:

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

```bash
python -m pytest
```

## What to expect from `pytest` on a fresh copy

```
12 failed, 24 passed, 1 skipped
```

- **24 passed**: `tests/test_template_files.py` checks that every
  template document exists and still has at least one `[PLACEHOLDER]`.
- **12 failed**: `tests/test_api.py` and `tests/test_config.py`. Each
  fails with `NotImplementedError: TODO: learner implements this`. That
  is expected: every failure is a function waiting for you to write it.
- **1 skipped**: the "finished files have no placeholders" check has
  nothing to check until you list a file in `FINISHED`.

### How the placeholder check works

A placeholder is text in square brackets that starts with a capital
letter and has no lowercase letters, such as `[PROBLEM STATEMENT]`.
Checkboxes (`- [ ]`) and Markdown links are ignored.

- A file **not** in `FINISHED` must still contain a placeholder. If it
  has none, either you finished it (add it to `FINISHED`) or something
  was deleted by mistake.
- A file **in** `FINISHED` must contain **no** placeholders. This
  catches a half-filled document you thought was done.

## Checklist for the first week

- [ ] Create your repository from this template and clone it.
- [ ] Set up the virtual environment and run `python -m pytest`; compare with the numbers above.
- [ ] Read the capstone brief twice. Record what it requires in `docs/00_brief.md`.
- [ ] Delete template parts the brief does not need (and say so in the commit message).
- [ ] Write open questions for the course team in `docs/00_brief.md`, section 6.
- [ ] Sketch the components in `docs/01_architecture.md`; rename the Mermaid boxes.
- [ ] Fill in the date and decider in `docs/adr/0001-record-architecture-decisions.md`.
- [ ] Rate the risks in `docs/03_risk_register.md`.
- [ ] Draft ten test questions in `docs/02_evaluation_plan.md` before writing any AI code.
- [ ] Write `health()` in `src/capstone/api.py` and watch its test turn green.
- [ ] Add the first row to `docs/evidence_log.md`, linking your commit.
- [ ] Push, and check both CI jobs on the repository's **Actions** tab.

## Continuous integration (CI)

Every push to `main` and every pull request runs two jobs:

- **working code** runs `tests/test_template_files.py`. It must pass.
- **learner progress** runs every test. It is allowed to fail
  (`continue-on-error: true`), so unfinished stubs do not block you;
  open the job's log to see how many tests pass so far.

## Docker

Run the full test suite in a container (12 failures expected, as above):

```bash
docker compose run --rm app
```

Run only the template checks:

```bash
docker compose run --rm app python -m pytest tests/test_template_files.py
```

The container runs as an ordinary user (`appuser`), not root. A local
`.env` file is passed in if one exists.

## What has and has not been tested

| Part | Tested? |
|------|---------|
| `python -m pytest` on Python 3.12 and 3.13 | Yes: 12 failed, 24 passed, 1 skipped, as described. |
| Placeholder check catches a filled-in file, and a "finished" file that still has placeholders | Yes, by editing a scratch copy of the repository. |
| Docker image: build, run as `appuser` on Python 3.12, default `pytest` command | Yes, but the build machine needed one extra certificate line for its own network proxy, so the Dockerfile exactly as committed was **not** built unchanged. |
| `docker-compose.yml` | Syntax checked with `docker compose config`; `docker compose run` itself **not** run. Needs Docker Compose 2.24 or later for the optional `.env`. |
| GitHub Actions workflow | **Not** run yet; it runs on the first push or pull request. |
| WSL setup steps | **Not** run on WSL; they are standard Ubuntu commands. |

## Rules for this project

- Public or synthetic data only. No personal, employer or client data.
- No API keys and no calls to real services, in code or in tests.
- The starter code uses only the Python standard library. Adding a
  framework or service is a decision to record in an ADR.

See [SECURITY.md](SECURITY.md).
