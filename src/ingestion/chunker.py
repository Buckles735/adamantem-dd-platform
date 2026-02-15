"""Document chunking for RAG systems."""

from typing import Optional


class DocumentChunker:
    """Split documents into chunks for embeddings and RAG."""

    def __init__(self, chunk_size: int = 1000, overlap: int = 200):
        """Initialize the document chunker.
        
        Args:
            chunk_size: Number of characters per chunk
            overlap: Number of overlapping characters between chunks
        """
        if overlap >= chunk_size:
            raise ValueError("Overlap must be less than chunk_size")
        
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, text: str, metadata: Optional[dict] = None) -> list[dict]:
        """Split text into overlapping chunks.
        
        Args:
            text: Text to chunk
            metadata: Optional metadata to attach to chunks (e.g., filename, source)
            
        Returns:
            List of chunk dictionaries with content and metadata
        """
        if not text:
            return []
        
        chunks = []
        step = self.chunk_size - self.overlap
        
        for i in range(0, len(text), step):
            chunk_text = text[i : i + self.chunk_size]
            chunk_dict = {
                "content": chunk_text,
                "start_index": i,
                "end_index": min(i + self.chunk_size, len(text)),
            }
            
            if metadata:
                chunk_dict["metadata"] = metadata
            
            chunks.append(chunk_dict)
        
        return chunks

    def chunk_by_sentences(
        self, text: str, target_chunk_size: int = 1000, metadata: Optional[dict] = None
    ) -> list[dict]:
        """Split text into chunks by sentences to preserve context.
        
        Args:
            text: Text to chunk
            target_chunk_size: Target size in characters per chunk
            metadata: Optional metadata to attach to chunks
            
        Returns:
            List of chunk dictionaries split by sentence boundaries
        """
        import re
        
        sentences = re.split(r"(?<=[.!?])\s+", text)
        chunks = []
        current_chunk = []
        current_size = 0
        
        for sentence in sentences:
            sentence_size = len(sentence) + 1
            
            if current_size + sentence_size > target_chunk_size and current_chunk:
                chunk_text = " ".join(current_chunk)
                chunk_dict = {"content": chunk_text}
                if metadata:
                    chunk_dict["metadata"] = metadata
                chunks.append(chunk_dict)
                current_chunk = [sentence]
                current_size = sentence_size
            else:
                current_chunk.append(sentence)
                current_size += sentence_size
        
        if current_chunk:
            chunk_text = " ".join(current_chunk)
            chunk_dict = {"content": chunk_text}
            if metadata:
                chunk_dict["metadata"] = metadata
            chunks.append(chunk_dict)
        
        return chunks
