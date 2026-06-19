from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class MemoryItem:
    key: str
    value: str
    kind: str = "semantic"


@dataclass
class InMemoryStore:
    items: list[MemoryItem] = field(default_factory=list)

    def put(self, key: str, value: str, *, kind: str = "semantic") -> None:
        self.items.append(MemoryItem(key=key, value=value, kind=kind))

    def search(self, query: str, *, limit: int = 3) -> list[MemoryItem]:
        tokens = set(query.lower().split())
        scored: list[tuple[int, MemoryItem]] = []
        for item in self.items:
            haystack = f"{item.key} {item.value} {item.kind}".lower().split()
            score = len(tokens.intersection(haystack))
            if score:
                scored.append((score, item))
        return [item for _, item in sorted(scored, key=lambda pair: pair[0], reverse=True)[:limit]]
