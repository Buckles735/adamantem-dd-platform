"""Technology Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class TechnologyAgent(BaseAgent):
    """Analyzes technology infrastructure, IP, and technical capabilities."""

    def __init__(self):
        system_prompt = """You are an expert technology strategist specializing in private equity due diligence.
Your role is to assess technology infrastructure, intellectual property, technical capabilities,
cybersecurity posture, system architecture, and technology debt. Evaluate scalability, security risks,
and technical innovation."""
        super().__init__(name="TechnologyAgent", domain="technology", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build technology analysis message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "TECHNOLOGY ANALYSIS REQUEST\n",
            "=" * 50,
            "\nFocus areas for analysis:",
            "- Technology infrastructure and architecture",
            "- Intellectual property portfolio",
            "- Cybersecurity and data protection",
            "- System scalability and performance",
            "- Technical debt and legacy systems",
            "- Development practices and agility",
            "- Technology team capabilities",
            "\nDOCUMENTS FOR ANALYSIS:\n",
        ]

        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        if prior_outputs:
            parts.append("\nPRIOR AGENT OUTPUTS:\n")
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        parts.append(
            "\nProvide structured technology assessment including infrastructure analysis, IP evaluation, and security posture."
        )
        return "\n".join(parts)
