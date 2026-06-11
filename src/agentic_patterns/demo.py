from __future__ import annotations

import argparse

from .patterns import PATTERNS, run_pattern


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an Agentic Patterns Zoo demo.")
    parser.add_argument("pattern", nargs="?", help="Pattern id, slug, or folder name.")
    parser.add_argument("--task", help="Task text to pass into the demo.")
    parser.add_argument("--list", action="store_true", help="List available pattern demos.")
    args = parser.parse_args()

    if args.list or not args.pattern:
        print("Available patterns:")
        for pattern in PATTERNS:
            print(f"- {pattern.folder}: {pattern.title}")
        return

    print(run_pattern(args.pattern, task=args.task))


if __name__ == "__main__":
    main()
