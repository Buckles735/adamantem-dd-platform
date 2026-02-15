"""Classification Agent for document routing and categorization."""

from core.agent_base import BaseAgent


class ClassificationAgent(BaseAgent):
    """Classifies and routes documents to appropriate analysis agents."""

    def __init__(self):
        system_prompt = """You are an expert document classifier specializing in due diligence materials.
Your role is to classify documents by domain, identify relevant topics, and determine
which analysis agents should review each document. Provide confidence scores for classifications."""
        super().__init__(name="ClassificationAgent", domain="classification", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build classification message with domain-specific focus areas."""
        documents = context.get("documents", [])

        parts = [
            "DOCUMENT CLASSIFICATION & ROUTING\n",
            "=" * 50,
            "\nClassification domains:",
            "- financial",
            "- commercial",
            "- technology",
            "- operations",
            "- legal",
            "- hr",
            "- esg",
            "\nFocus areas:",
            "- Primary domain assignment",
            "- Secondary domain assignments",
            "- Relevance confidence score",
            "- Key topics and keywords",
            "- Routing recommendations",
            "\nDOCUMENTS TO CLASSIFY:\n",
        ]

        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        parts.append(
            "\nClassify each document by domain with confidence scores and provide routing recommendations."
        )
        return "\n".join(parts)
