"""The front door of the application: what a caller can ask it to do.

Concept: an API (application programming interface) is a short, fixed
list of operations with agreed inputs and outputs. AS400 analogy: the
parameter list (*ENTRY PLIST) of a program that other programs CALL.
Alteryx analogy: the input and output anchors of a macro.

These are plain Python functions, not web endpoints. Choosing a web
framework (for example FastAPI or Flask) to put them behind HTTP is a
decision to record in an ADR: see docs/adr/.

Every body below is an empty stub. Writing them is your exercise; the
tests in tests/test_api.py say what each one must do.
"""


def health() -> dict:
    """Report that the application is up.

    Returns a dictionary such as ``{"status": "ok"}``. No model calls,
    no files, no network: it must answer instantly. AS400 analogy: the
    "is the subsystem active?" check an operator does before a batch run.
    """
    raise NotImplementedError("TODO: learner implements this")


def ask(payload: dict) -> dict:
    """Answer one question.

    Rules:
    - ``payload`` must contain a key ``"question"`` whose value is a
      non-empty string (spaces only counts as empty). Otherwise raise
      ``ValueError`` with a message that says what is wrong.
    - The reply is a dictionary with two keys:
      ``"answer"`` (a string) and ``"sources"`` (a list saying where the
      answer came from; it may be empty).

    What produces the answer (retrieval, a model, an agent) depends on
    the capstone brief: [ANSWER SOURCE DECIDED BY THE BRIEF].
    """
    raise NotImplementedError("TODO: learner implements this")
