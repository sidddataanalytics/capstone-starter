"""Settings: the values that change between laptops, CI and production.

Concept: keep settings out of the code and pass them in. AS400 analogy:
a data area or the parameters on a SBMJOB, instead of constants
hard-coded in the RPG source. Alteryx analogy: workflow constants.

``load_settings`` receives the settings as a plain dictionary. It must
not read the real environment itself (no ``os.environ`` inside the
function). The caller decides where the values come from, which lets a
test hand in a fake dictionary. Example call from a start-up script:

    import os
    settings = load_settings(dict(os.environ))

The exact list of names depends on the capstone brief:
[SETTINGS LIST DECIDED BY THE BRIEF].
"""

# Names that must be present. Extend this tuple when the brief needs more.
REQUIRED_NAMES = ("MODEL_NAME", "MAX_TOKENS")


def load_settings(env: dict) -> dict:
    """Build the settings dictionary from ``env``.

    Rules:
    - Read ``MODEL_NAME`` (kept as a string) and ``MAX_TOKENS``
      (converted to an int) from ``env``.
    - If a required name is missing, raise ``KeyError`` with a clear
      message that names the missing setting.
    - Do not touch the real environment; use only ``env``.
    - Return a new dictionary; do not change ``env``.
    """
    raise NotImplementedError("TODO: learner implements this")
