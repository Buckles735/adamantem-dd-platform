"""Commercial Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class CommercialAgent(BaseAgent):
    """Analyzes market position, customer relationships, and revenue quality."""

    def __init__(self):
        system_prompt = """You are an expert commercial strategist specializing in private equity due diligence.
Your role is to analyze market dynamics, competitive positioning, customer concentration,
revenue quality, pricing power, and growth strategies. Identify market opportunities and competitive threats."""
        super().__init__(name="CommercialAgent", domain="commercial", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build commercial analysis message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "COMMERCIAL ANALYSIS REQUEST\n",
            "=" * 50,
            "\nFocus areas for analysis:",
            "- Market size and growth rates",
            "- Competitive positioning and differentiation",
            "- Customer concentration and retention",
            "- Pricing power and pricing strategy",
            "- Sales and marketing effectiveness",
            "- Product/service quality and innovation",
            "- Customer satisfaction and NPS metrics",
            "\nDOCUMENTS FOR ANALYSIS:\n",
        ]

        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        if prior_outputs:
            parts.append("\nPRIOR AGENT OUTPUTS:\n")
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        parts.append(
            "\nProvide structured commercial assessment including market analysis, competitive position, and growth opportunities."
        )
        return "\n".join(parts)
