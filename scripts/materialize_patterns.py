from __future__ import annotations

from pathlib import Path

from agentic_patterns.patterns import write_pattern_scaffold


if __name__ == "__main__":
    write_pattern_scaffold(Path(__file__).resolve().parents[1])
