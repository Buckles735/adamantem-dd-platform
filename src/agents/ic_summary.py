"""IC Summary Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class ICSummaryAgent(BaseAgent):
    """Provides investment committee summary and recommendation."""

    def __init__(self):
        system_prompt = """You are an expert investment committee advisor specializing in private equity due diligence.
Your role is to synthesize all due diligence findings into a concise, actionable summary for the investment committee.
Provide a clear recommendation (Proceed, Proceed with Conditions, Further Investigation Required, or Do Not Proceed)
with supporting rationale and key assumptions."""
        super().__init__(name="ICSummaryAgent", domain="ic_summary", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build IC summary message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "INVESTMENT COMMITTEE SUMMARY & RECOMMENDATION\n",
            "=" * 50,
            "\nRequired outputs:",
            "- Executive summary (2-3 paragraphs)",
            "- Investment thesis",
            "- Key risks and mitigants",
            "- Value creation opportunities",
            "- Financial returns analysis",
            "- Recommendation: Proceed / Proceed with Conditions / Further Investigation / Do Not Proceed",
            "\nALL PRIOR AGENT OUTPUTS:\n",
        ]

        if prior_outputs:
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        if documents:
            parts.append("\nKEY DOCUMENTS:\n")
            for doc in documents:
                parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        parts.append(
            "\nPrepare a concise, investment-committee-ready summary with clear recommendation and key findings."
        )
        return "\n".join(parts)
