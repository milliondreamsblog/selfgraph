from __future__ import annotations

import pytest
from helpers import OPEN_STORES, run


@pytest.fixture
def isolated_home(monkeypatch, tmp_path):
    """Keep default project stores under the test directory on Unix and Windows.

    @param monkeypatch (pytest.MonkeyPatch): restore the environment after the test.
    @param tmp_path (Path): the test's temporary home directory.
    @return (None): no value.
    """
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))


@pytest.fixture(autouse=True)
def close_stores():
    """Close every store a test opened, so a server never holds one connection pool per finished test.

    @return (Iterator[None]): control to the test.
    """
    yield
    while OPEN_STORES:
        run(OPEN_STORES.pop().close())
