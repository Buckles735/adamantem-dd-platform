"""Value Creation Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class ValueCreationAgent(BaseAgent):
    """Synthesizes opportunities for value creation across all domains."""

    def __init__(self):
        system_prompt = """You are an expert value creation strategist specializing in private equity due diligence.
Your role is to synthesize insights from all domain analyses and identify specific,
actionable opportunities for value creation. Focus on operational improvements, strategic initiatives,
and financial engineering opportunities that can drive returns."""
        super().__init__(name="ValueCreationAgent", domain="value_creation", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build value creation synthesis message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "VALUE CREATION OPPORTUNITY SYNTHESIS\n",
            "=" * 50,
            "\nFocus areas for synthesis:",
            "- Revenue growth opportunities (organic and inorganic)",
            "- Cost optimization and operational efficiency",
            "- Asset efficiency and working capital improvements",
            "- Strategic initiatives and capability building",
            "- Market expansion and M&A opportunities",
            "- Financial structure optimization",
            "- Management and organizational improvements",
            "\nPRIOR AGENT OUTPUTS TO SYNTHESIZE:\n",
        ]

        if prior_outputs:
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        if documents:
            parts.append("\nDOCUMENTS FOR REFERENCE:\n")
            for doc in documents:
                parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        parts.append(
            "\nSynthesize all domain insights and provide a comprehensive value creation strategy with specific, quantifiable opportunities."
        )
        return "\n".join(parts)
