"""Tests for capstone.config.

These FAIL today with NotImplementedError. Every setting below is a
fake value invented for the test; no real keys or model names needed.
"""

import pytest

from capstone.config import load_settings

FAKE_ENV = {"MODEL_NAME": "fake-model", "MAX_TOKENS": "256"}


def test_reads_names_from_the_given_dict():
    settings = load_settings(dict(FAKE_ENV))
    assert settings["MODEL_NAME"] == "fake-model"
    assert settings["MAX_TOKENS"] == 256


@pytest.mark.parametrize("missing", ["MODEL_NAME", "MAX_TOKENS"])
def test_missing_name_raises_keyerror_naming_it(missing):
    env = dict(FAKE_ENV)
    del env[missing]
    with pytest.raises(KeyError, match=missing):
        load_settings(env)


def test_does_not_read_the_real_environment(monkeypatch):
    # Put a different value in the real environment; it must be ignored.
    monkeypatch.setenv("MODEL_NAME", "value-from-real-environment")
    settings = load_settings(dict(FAKE_ENV))
    assert settings["MODEL_NAME"] == "fake-model"


def test_does_not_change_the_input():
    env = dict(FAKE_ENV)
    load_settings(env)
    assert env == FAKE_ENV
