import sys
from types import SimpleNamespace

from ghvfs import checks


def test_python_only_omits_cargo():
    assert checks.check_commands() == [[sys.executable, "-m", "pytest"]]


def test_rust_check_appends_locked_cargo():
    assert checks.check_commands(rust=True) == [
        [sys.executable, "-m", "pytest"],
        ["cargo", "test", "--locked"],
    ]


def test_run_checks_stops_at_first_failure(monkeypatch):
    calls = []

    def fake_run(command, **kwargs):
        calls.append(command)
        return SimpleNamespace(returncode=7)

    monkeypatch.setattr(checks.subprocess, "run", fake_run)
    assert checks.run_checks(rust=True) == 7
    assert calls == checks.check_commands(rust=True)[:1]


def test_run_checks_runs_every_suite(monkeypatch):
    calls = []

    def fake_run(command, **kwargs):
        calls.append(command)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(checks.subprocess, "run", fake_run)
    assert checks.run_checks(rust=True) == 0
    assert calls == checks.check_commands(rust=True)
