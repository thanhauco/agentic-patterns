from __future__ import annotations

from dataclasses import dataclass



@dataclass(frozen=True)
class EvaluationResult:
    name: str
    score: float
    notes: str


def exact_contains(name: str, output: str, expected_terms: list[str]) -> EvaluationResult:
    matched = [term for term in expected_terms if term.lower() in output.lower()]
    score = len(matched) / max(1, len(expected_terms))
    return EvaluationResult(name=name, score=score, notes=f"matched={matched}")


def aggregate(results: list[EvaluationResult]) -> EvaluationResult:
    if not results:
        return EvaluationResult(name="aggregate", score=0.0, notes="no results")
    score = sum(result.score for result in results) / len(results)
    notes = "; ".join(f"{result.name}:{result.score:.2f}" for result in results)
    return EvaluationResult(name="aggregate", score=score, notes=notes)
