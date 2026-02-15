"""Operations Agent for due diligence analysis."""

from core.agent_base import BaseAgent


class OperationsAgent(BaseAgent):
    """Analyzes operational efficiency, processes, and capability."""

    def __init__(self):
        system_prompt = """You are an expert operations strategist specializing in private equity due diligence.
Your role is to analyze operational processes, efficiency metrics, capability maturity,
supply chain management, manufacturing/service delivery, and operational risks.
Identify opportunities for optimization and capability improvements."""
        super().__init__(name="OperationsAgent", domain="operations", system_prompt=system_prompt)

    def _build_user_message(self, context: dict) -> str:
        """Build operations analysis message with domain-specific focus areas."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "OPERATIONS ANALYSIS REQUEST\n",
            "=" * 50,
            "\nFocus areas for analysis:",
            "- Operational efficiency and cost structure",
            "- Supply chain and procurement",
            "- Manufacturing/service delivery capability",
            "- Quality control and defect rates",
            "- Capacity utilization and scalability",
            "- Process documentation and controls",
            "- Operational risk management",
            "\nDOCUMENTS FOR ANALYSIS:\n",
        ]

        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        if prior_outputs:
            parts.append("\nPRIOR AGENT OUTPUTS:\n")
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{str(output)}\n")

        parts.append(
            "\nProvide structured operations assessment including efficiency analysis, capability review, and improvement opportunities."
        )
        return "\n".join(parts)
