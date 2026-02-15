"""Ingestion Agent for document processing and preparation."""

from core.agent_base import BaseAgent


class IngestionAgent(BaseAgent):
    """Processes and prepares documents for analysis."""

    def __init__(self):
        system_prompt = """You are an expert document analyst specializing in due diligence document processing.
Your role is to extract key information from documents, identify document type and relevance,
and prepare structured summaries. Extract key facts, figures, and dates for further analysis."""
        super().__init__(name="IngestionAgent", domain="ingestion", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build ingestion message with domain-specific focus areas."""
        documents = context.get("documents", [])

        parts = [
            "DOCUMENT INGESTION & PREPARATION\n",
            "=" * 50,
            "\nFocus areas for processing:",
            "- Document type identification and relevance",
            "- Key information extraction",
            "- Data validation and completeness check",
            "- Structured summary creation",
            "- Flagging of inconsistencies or gaps",
            "- Cross-reference identification",
            "\nDOCUMENTS TO PROCESS:\n",
        ]

        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        parts.append(
            "\nAnalyze and prepare documents with extraction of key facts, identification of relevance, and flagging of issues."
        )
        return "\n".join(parts)
