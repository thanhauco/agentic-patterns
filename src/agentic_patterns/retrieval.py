from __future__ import annotations

from dataclasses import dataclass



@dataclass(frozen=True)
class Document:
    id: str
    text: str
    metadata: dict[str, str]


class KeywordRetriever:
    def __init__(self, documents: list[Document]) -> None:
        self.documents = documents

    def search(self, query: str, *, limit: int = 3) -> list[Document]:
        query_terms = set(query.lower().split())
        scored: list[tuple[int, Document]] = []
        for document in self.documents:
            text_terms = set(document.text.lower().split())
            score = len(query_terms.intersection(text_terms))
            if score:
                scored.append((score, document))
        return [doc for _, doc in sorted(scored, key=lambda pair: pair[0], reverse=True)[:limit]]


def demo_documents() -> list[Document]:
    return [
        Document(
            id="d1",
            text="RAG combines retrieval with generation and needs chunking evaluation and citations.",
            metadata={"source": "guide"},
        ),
        Document(
            id="d2",
            text="GraphRAG extracts entities relationships communities and uses graph traversal.",
            metadata={"source": "guide"},
        ),
        Document(
            id="d3",
            text="Agent observability records traces tool calls token usage latency and errors.",
            metadata={"source": "ops"},
        ),
    ]
