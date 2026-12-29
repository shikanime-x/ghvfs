import subprocess
import sys


def check_commands(*, rust: bool = False) -> list[list[str]]:
    commands = [[sys.executable, "-m", "pytest"]]
    if rust:
        commands.append(["cargo", "test", "--locked"])
    return commands


def run_checks(*, rust: bool = False) -> int:
    for command in check_commands(rust=rust):
        print("$ " + " ".join(command), flush=True)
        result = subprocess.run(command, check=False)
        if result.returncode:
            return result.returncode
    return 0
