"""RAG retrieval layer for document access."""

from dataclasses import dataclass, field


@dataclass
class RetrievedChunk:
    """A single chunk retrieved from the vector store."""

    content: str
    source_file: str
    page: int
    section: str
    score: float
    metadata: dict = field(default_factory=dict)


class RAGRetriever:
    """Retrieval-augmented generation layer.

    Supports hybrid search (dense + sparse) with optional re-ranking.
    In production, wire this up to Pinecone/Weaviate.
    """

    def __init__(self, vector_store=None):
        self.vector_store = vector_store

    def retrieve(
        self,
        query: str,
        domain: str | None = None,
        top_k: int = 20,
        rerank: bool = True,
    ) -> list[RetrievedChunk]:
        """Retrieve relevant document chunks for a query."""
        if self.vector_store is None:
            return []

        # Step 1: Dense vector search
        filters = {"domain": domain} if domain else {}
        candidates = self.vector_store.search(
            query=query, top_k=top_k * 3, filters=filters
        )

        # Step 2: Keyword boost (hybrid search)
        keywords = self._extract_keywords(query)
        for chunk in candidates:
            hits = sum(1 for kw in keywords if kw.lower() in chunk.content.lower())
            chunk.score = chunk.score * 0.7 + (hits / max(len(keywords), 1)) * 0.3

        # Step 3: Re-rank by combined score
        if rerank:
            candidates.sort(key=lambda c: c.score, reverse=True)

        return candidates[:top_k]

    def retrieve_for_agent(
        self, agent_domain: str, questions: list[str]
    ) -> list[RetrievedChunk]:
        """Retrieve documents for a specific agent using its key questions."""
        all_chunks = []
        seen: set[str] = set()

        for question in questions:
            chunks = self.retrieve(question, domain=agent_domain)
            for chunk in chunks:
                chunk_id = f"{chunk.source_file}:{chunk.page}:{hash(chunk.content)}"
                if chunk_id not in seen:
                    seen.add(chunk_id)
                    all_chunks.append(chunk)

        return sorted(all_chunks, key=lambda c: c.score, reverse=True)

    @staticmethod
    def _extract_keywords(query: str) -> list[str]:
        """Simple keyword extraction. Replace with NLP in production."""
        stop_words = {
            "the", "a", "an", "is", "are", "was", "were", "what",
            "how", "does", "do", "this", "that", "for", "and", "or",
            "in", "on", "at", "to", "of", "with", "by",
        }
        return [w for w in query.lower().split() if w not in stop_words and len(w) > 2]
