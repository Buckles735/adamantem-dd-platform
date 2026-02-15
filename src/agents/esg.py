"""ESG Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class ESGAgent(BaseAgent):
    """Analyzes environmental, social, and governance factors."""

    def __init__(self):
        system_prompt = """You are an expert in Environmental, Social, and Governance (ESG) analysis specializing in private equity due diligence.
Your role is to assess environmental compliance and carbon footprint, social responsibility and community impact,
governance structure and board composition, and ESG risk management.
Identify material ESG risks and opportunities for improvement."""
        super().__init__(name="ESGAgent", domain="esg", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build ESG analysis message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "ESG ANALYSIS REQUEST\n",
            "=" * 50,
            "\nFocus areas for analysis:",
            "- Environmental compliance and emissions",
            "- Carbon footprint and sustainability",
            "- Social responsibility and community impact",
            "- Labor practices and supply chain ethics",
            "- Governance structure and board independence",
            "- Executive compensation and incentives",
            "- Risk management and compliance frameworks",
            "\nDOCUMENTS FOR ANALYSIS:\n",
        ]

        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        if prior_outputs:
            parts.append("\nPRIOR AGENT OUTPUTS:\n")
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        parts.append(
            "\nProvide structured ESG assessment including environmental analysis, social impact review, and governance evaluation."
        )
        return "\n".join(parts)
