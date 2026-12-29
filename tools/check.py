import argparse

from ghvfs.checks import run_checks


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rust", action="store_true")
    return run_checks(rust=parser.parse_args().rust)


if __name__ == "__main__":
    raise SystemExit(main())
