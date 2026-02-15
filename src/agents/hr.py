"""HR Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class HRAgent(BaseAgent):
    """Analyzes human resources, organizational structure, and people risks."""

    def __init__(self):
        system_prompt = """You are an expert in human resources and organizational development specializing in private equity due diligence.
Your role is to assess organizational structure, management team capability,
employee retention and culture, compensation and benefits, and people-related risks.
Identify key person dependencies and organizational capability gaps."""
        super().__init__(name="HRAgent", domain="hr", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build HR analysis message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "HR & ORGANIZATIONAL ANALYSIS REQUEST\n",
            "=" * 50,
            "\nFocus areas for analysis:",
            "- Management team composition and experience",
            "- Organizational structure and reporting",
            "- Key person dependencies",
            "- Employee retention and turnover",
            "- Compensation and benefits structure",
            "- Organizational culture and engagement",
            "- Succession planning and capability gaps",
            "\nDOCUMENTS FOR ANALYSIS:\n",
        ]

        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        if prior_outputs:
            parts.append("\nPRIOR AGENT OUTPUTS:\n")
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        parts.append(
            "\nProvide structured HR assessment including management evaluation, organizational analysis, and talent risks."
        )
        return "\n".join(parts)
