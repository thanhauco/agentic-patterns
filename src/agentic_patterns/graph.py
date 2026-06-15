from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass


@dataclass(frozen=True)
class Edge:
    source: str
    target: str
    relation: str


class KnowledgeGraph:
    def __init__(self, edges: list[Edge]) -> None:
        self.edges = edges
        self._adjacency: dict[str, list[Edge]] = defaultdict(list)
        for edge in edges:
            self._adjacency[edge.source].append(edge)

    def neighborhood(self, start: str, *, depth: int = 2) -> list[Edge]:
        seen = {start}
        queue: deque[tuple[str, int]] = deque([(start, 0)])
        result: list[Edge] = []
        while queue:
            node, current_depth = queue.popleft()
            if current_depth >= depth:
                continue
            for edge in self._adjacency.get(node, []):
                result.append(edge)
                if edge.target not in seen:
                    seen.add(edge.target)
                    queue.append((edge.target, current_depth + 1))
        return result


def demo_graph() -> KnowledgeGraph:
    return KnowledgeGraph(
        [
            Edge("RAG", "Retriever", "uses"),
            Edge("Retriever", "Documents", "searches"),
            Edge("GraphRAG", "KnowledgeGraph", "uses"),
            Edge("KnowledgeGraph", "Entities", "contains"),
            Edge("KnowledgeGraph", "Relationships", "contains"),
        ]
    )
