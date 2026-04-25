"""Runnable demo for Deep Research.

Pattern folder: 26-deep-research
Summary: Run long-horizon research with decomposition, iterative search, verification, and synthesis.
Shared implementation: agentic_patterns.patterns.DEMO_RUNNERS["deep_research"]
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


REPO_ROOT = Path(__file__).resolve().parents[2]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from agentic_patterns.patterns import find_pattern, run_pattern


PATTERN = "26-deep-research"
TITLE = "Deep Research"
SUMMARY = 'Run long-horizon research with decomposition, iterative search, verification, and synthesis.'
DEFAULT_TASK = "Show how Deep Research helps build reliable agentic systems."


def describe() -> None:
    pattern = find_pattern(PATTERN)
    print(f"{pattern.id}. {pattern.title}")
    print(pattern.summary)
    print("\nUse when:")
    for item in pattern.use_when:
        print(f"- {item}")
    print("\nImplementation notes:")
    for item in pattern.implementation_notes:
        print(f"- {item}")
    print(f"\nShared runner: DEMO_RUNNERS[{pattern.demo_kind!r}]")


def main() -> None:
    parser = argparse.ArgumentParser(description=SUMMARY)
    parser.add_argument("--task", default=DEFAULT_TASK, help="Task text to feed into this pattern.")
    parser.add_argument("--describe", action="store_true", help="Print pattern notes before running.")
    args = parser.parse_args()

    if args.describe:
        describe()
        print("\nDemo output:")

    print(run_pattern(PATTERN, task=args.task))


if __name__ == "__main__":
    main()
