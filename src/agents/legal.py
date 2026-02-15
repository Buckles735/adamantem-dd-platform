"""Legal Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class LegalAgent(BaseAgent):
    """Analyzes legal and regulatory compliance, contracts, and litigation risks."""

    def __init__(self):
        system_prompt = """You are an expert legal counsel specializing in private equity due diligence.
Your role is to analyze legal and regulatory compliance, material contracts,
intellectual property rights, litigation and regulatory history, and legal risks.
Identify material legal obligations and compliance issues."""
        super().__init__(name="LegalAgent", domain="legal", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build legal analysis message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "LEGAL ANALYSIS REQUEST\n",
            "=" * 50,
            "\nFocus areas for analysis:",
            "- Regulatory compliance and licenses",
            "- Material contracts and key terms",
            "- Intellectual property protection",
            "- Litigation and dispute history",
            "- Employment and labor compliance",
            "- Environmental and health & safety",
            "- Insurance coverage and claims",
            "\nDOCUMENTS FOR ANALYSIS:\n",
        ]

        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        if prior_outputs:
            parts.append("\nPRIOR AGENT OUTPUTS:\n")
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        parts.append(
            "\nProvide structured legal assessment including compliance evaluation, contract analysis, and legal risk identification."
        )
        return "\n".join(parts)
