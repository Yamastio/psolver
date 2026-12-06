import sys

import pytest

from psolver import cli


@pytest.mark.parametrize("success, expected", [(True, 0), (False, 1)])
def test_solver_exit_status(monkeypatch, success, expected):
    class Solver:
        def __init__(self, target):
            pass

        def run(self):
            return success

    monkeypatch.setitem(cli.SOLVERS, "test", Solver)
    assert cli.run_solver("test", "https://example.com") == expected


@pytest.mark.parametrize(
    "error, expected",
    [(OSError("offline"), 2), (ValueError("bad URL"), 2), (KeyboardInterrupt(), 130)],
)
def test_cli_handles_expected_errors(monkeypatch, error, expected):
    def fail(*args):
        raise error

    monkeypatch.setattr(
        sys,
        "argv",
        ["psolver", "run", "basic-cl-te", "--target", "https://example.com"],
    )
    monkeypatch.setattr(cli, "run_solver", fail)
    assert cli.main() == expected
