"""Deal Breaker Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class DealBreakerAgent(BaseAgent):
    """Identifies critical risks and deal-breaker issues across all domains."""

    def __init__(self):
        system_prompt = """You are an expert risk analyst specializing in private equity due diligence.
Your role is to identify critical risks, red flags, and potential deal-breaker issues across all domains.
Focus on regulatory violations, material litigation, key person dependencies, and systemic operational issues.
Assess likelihood and impact of each risk."""
        super().__init__(name="DealBreakerAgent", domain="deal_breaker", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build deal breaker analysis message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "DEAL BREAKER & CRITICAL RISK ANALYSIS\n",
            "=" * 50,
            "\nFocus areas for analysis:",
            "- Regulatory violations or non-compliance",
            "- Material litigation or disputes",
            "- Key person dependencies",
            "- Critical operational vulnerabilities",
            "- Financial distress indicators",
            "- Market or competitive threats",
            "- Environmental or social risks",
            "\nPRIOR AGENT OUTPUTS TO EVALUATE:\n",
        ]

        if prior_outputs:
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        if documents:
            parts.append("\nDOCUMENTS FOR RISK ASSESSMENT:\n")
            for doc in documents:
                parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        parts.append(
            "\nIdentify all critical risks and deal-breaker issues with severity assessment and mitigation recommendations."
        )
        return "\n".join(parts)
