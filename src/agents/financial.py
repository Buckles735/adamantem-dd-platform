"""Financial Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class FinancialAgent(BaseAgent):
    """Analyzes financial statements, metrics, and capital structure."""

    def __init__(self):
        system_prompt = """You are an expert financial analyst specializing in private equity due diligence.
Your role is to analyze financial statements, revenue models, profitability, cash flow, debt structures,
and financial metrics. Focus on identifying trends, red flags, and opportunities for value creation.
Evaluate financial health, sustainability of margins, and capital efficiency."""
        super().__init__(name="FinancialAgent", domain="financial", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build financial analysis message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "FINANCIAL ANALYSIS REQUEST\n",
            "=" * 50,
            "\nFocus areas for analysis:",
            "- Revenue trends and growth rates",
            "- EBITDA and operating margins",
            "- Cash flow generation and conversion",
            "- Debt levels and covenant compliance",
            "- Working capital efficiency",
            "- Capital expenditure trends",
            "- Financial forecasting accuracy",
            "\nDOCUMENTS FOR ANALYSIS:\n",
        ]

        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        if prior_outputs:
            parts.append("\nPRIOR AGENT OUTPUTS:\n")
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        parts.append(
            "\nProvide structured financial assessment including key metrics, trends, risks, and opportunities."
        )
        return "\n".join(parts)
