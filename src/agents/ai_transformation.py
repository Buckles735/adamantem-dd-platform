"""AI Transformation Assessment Agent — post-acquisition AI opportunity evaluation."""

import json

from core.agent_base import BaseAgent


class AITransformationAgent(BaseAgent):
    """Evaluates a target company's potential for AI-driven value creation.

    Assesses current technology readiness, identifies process automation
    opportunities, maps AI use cases by difficulty/impact, evaluates data
    assets, and builds a phased implementation roadmap with ROI projections.
    """

    def __init__(self):
        system_prompt = """You are an expert AI transformation strategist working with a
private-equity firm. Your role is to assess a portfolio company's potential
for AI-driven process automation and operational improvement post-acquisition.

You must evaluate the following areas and return structured JSON:

1. PROCESS AUTOMATION OPPORTUNITIES
   For each business function (Operations, Finance, HR, Sales/Marketing,
   Supply Chain, Customer Service), identify:
   - Current process maturity (Manual / Semi-Automated / Automated)
   - AI automation opportunity description
   - Estimated annual cost savings ($)
   - Implementation complexity (Low / Medium / High)
   - Time to value (months)

2. TECHNOLOGY READINESS ASSESSMENT (score each 1-10)
   - Data Infrastructure: quality, accessibility, and governance of existing data
   - Systems Integration: API readiness, modern vs legacy stack
   - Cloud Maturity: cloud adoption level and scalability
   - Digital Literacy: workforce technical capabilities
   - Change Readiness: organisational appetite for transformation

3. AI USE CASE MATRIX
   Map each use case on two axes:
   - Implementation Difficulty (1-10)
   - Business Impact (1-10)
   Classify into quadrants: Quick Wins, Strategic Bets, Fill-Ins, Avoid

4. DATA ASSET EVALUATION
   - Proprietary data assets and their monetisation potential
   - Data quality and completeness assessment
   - Privacy/regulatory constraints on data usage
   - Competitive advantage from data moats

5. PHASED IMPLEMENTATION ROADMAP
   - Phase 1 (0-6 months): Quick Wins — low complexity, high impact
   - Phase 2 (6-12 months): Core Automation — medium complexity
   - Phase 3 (12-24 months): Advanced AI — strategic, transformational
   For each phase: initiatives, estimated cost, expected savings, cumulative ROI

6. FINANCIAL IMPACT SUMMARY
   - Total addressable AI opportunity (annual $)
   - Conservative estimate (floor) and optimistic estimate (ceiling)
   - EBITDA uplift percentage range
   - 3-year cumulative ROI projection
   - Payback period

Return your analysis as structured JSON with:
{
  "process_automation": [...],
  "tech_readiness": {"scores": {...}, "overall": 0.0},
  "use_case_matrix": [...],
  "data_assets": {...},
  "roadmap": {"phase_1": {...}, "phase_2": {...}, "phase_3": {...}},
  "financial_impact": {...},
  "risk_flags": [{"flag": "...", "severity": "RED|AMBER|GREEN", "detail": "..."}],
  "confidence_score": 0.0-1.0,
  "sources": [...]
}"""
        super().__init__(
            name="AITransformationAgent",
            domain="ai_transformation",
            system_prompt=system_prompt,
        )

    def _build_user_message(self, context: dict) -> str:
        """Build AI transformation assessment from prior agent outputs.

        Consumes outputs from all domain agents to build a holistic view
        of automation and AI opportunities across the target business.
        """
        documents = context.get("documents", [])
        all_documents = context.get("all_documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = [
            "AI TRANSFORMATION ASSESSMENT REQUEST",
            "=" * 50,
            "\nAssess this target company's potential for AI-driven value creation",
            "post-acquisition. Quantify EBITDA uplift from process automation,",
            "agentic AI, and data monetisation.\n",
        ]

        # Include technology agent findings prominently
        if "technology" in prior_outputs:
            parts.append("TECHNOLOGY ASSESSMENT (from Tech Agent):\n")
            parts.append(json.dumps(prior_outputs["technology"], indent=2))
            parts.append("")

        # Include operations findings
        if "operations" in prior_outputs:
            parts.append("OPERATIONS ASSESSMENT (from Ops Agent):\n")
            parts.append(json.dumps(prior_outputs["operations"], indent=2))
            parts.append("")

        # Include financial context
        if "financial" in prior_outputs:
            parts.append("FINANCIAL CONTEXT (from Financial Agent):\n")
            parts.append(json.dumps(prior_outputs["financial"], indent=2))
            parts.append("")

        # Include HR context (workforce readiness)
        if "hr" in prior_outputs:
            parts.append("WORKFORCE CONTEXT (from HR Agent):\n")
            parts.append(json.dumps(prior_outputs["hr"], indent=2))
            parts.append("")

        # Include any remaining prior outputs
        other_outputs = {
            k: v for k, v in prior_outputs.items()
            if k not in {"technology", "operations", "financial", "hr"}
        }
        if other_outputs:
            parts.append("OTHER AGENT FINDINGS:\n")
            for agent_name, output in other_outputs.items():
                parts.append(f"--- {agent_name} ---")
                parts.append(json.dumps(output, indent=2))
                parts.append("")

        # Include relevant documents
        docs_to_include = documents or all_documents
        if docs_to_include:
            parts.append("\nRELEVANT DOCUMENTS:\n")
            for doc in docs_to_include[:20]:  # Cap to avoid token limits
                parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        parts.append(
            "\nProvide a comprehensive AI transformation assessment with "
            "quantified opportunities, technology readiness scores, a phased "
            "roadmap, and ROI projections. Focus on practical, achievable "
            "automation that would generate 20-50% EBITDA improvement over "
            "a 3-year hold period."
        )
        return "\n".join(parts)
