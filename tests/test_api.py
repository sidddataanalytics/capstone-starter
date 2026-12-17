"""Tests for capstone.api.

These FAIL today with NotImplementedError: each failure is a function
waiting for you to write it. They use no network and no real model.
"""

import pytest

from capstone.api import ask, health


def test_health_returns_a_dict():
    assert isinstance(health(), dict)


def test_ask_reply_has_answer_and_sources():
    reply = ask({"question": "What is this project about?"})
    assert isinstance(reply, dict)
    assert isinstance(reply["answer"], str)
    assert isinstance(reply["sources"], list)


@pytest.mark.parametrize(
    "payload",
    [
        {},                       # no "question" key
        {"question": ""},         # empty string
        {"question": "   "},      # spaces only
        {"question": 42},         # not a string
        {"question": None},       # not a string
    ],
)
def test_ask_rejects_a_bad_question(payload):
    with pytest.raises(ValueError):
        ask(payload)
