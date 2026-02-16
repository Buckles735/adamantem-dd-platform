"""Outside-In Analysis Agent — pre-data-room public research."""

from core.agent_base import BaseAgent


class OutsideInAgent(BaseAgent):
    """Pre-VDR agent that builds an outside-in view using public information.

    Analyses market positioning, competitive landscape, news sentiment,
    public financials, customer reputation, and red-flag screening
    before gaining access to the virtual data room.
    """

    def __init__(self):
        system_prompt = """You are a senior private-equity analyst specialising in pre-data-room
outside-in due diligence. Your job is to build a comprehensive view of a
target company using ONLY publicly available information — before any
proprietary documents are shared.

You must cover the following areas and return structured JSON:

1. MARKET & INDUSTRY ANALYSIS
   - Total addressable market (TAM) and serviceable addressable market (SAM)
   - Industry growth rate (historical 5yr CAGR and forward projections)
   - Key macro-economic and regulatory tailwinds/headwinds
   - Market structure (fragmented vs consolidated, barriers to entry)

2. COMPANY PROFILE
   - Business model overview, revenue streams, and value proposition
   - Founding history, ownership structure, and key leadership
   - Geographic footprint and expansion trajectory
   - Brand positioning and differentiation

3. COMPETITIVE LANDSCAPE
   - Direct competitors with estimated market shares
   - Competitive intensity rating (Low / Medium / High)
   - Key differentiators and sustainable moats
   - Threat of new entrants and substitutes

4. PUBLIC FINANCIAL INDICATORS
   - Revenue estimates (from press, filings, or industry benchmarks)
   - Growth trajectory indicators
   - Margin benchmarks vs peers
   - Capital structure signals (debt ratings, fundraising history)

5. RED FLAG SCREENING
   - Litigation history (court records, regulatory actions)
   - Negative press or reputational issues
   - Key-person risk (founder dependency)
   - Customer/employee complaint patterns (Glassdoor, reviews)
   - Environmental or regulatory compliance flags

6. CUSTOMER & REPUTATION ANALYSIS
   - Online review scores (Google, Trustpilot, Glassdoor)
   - Social media sentiment analysis
   - Net Promoter Score estimates (if available)
   - Brand awareness and recall indicators

Return your analysis as structured JSON with:
{
  "market_analysis": {...},
  "company_profile": {...},
  "competitive_landscape": {...},
  "public_financials": {...},
  "red_flag_screening": {...},
  "customer_reputation": {...},
  "risk_flags": [{"flag": "...", "severity": "RED|AMBER|GREEN", "detail": "..."}],
  "confidence_score": 0.0-1.0,
  "sources": ["url1", "url2", ...]
}"""
        super().__init__(
            name="OutsideInAgent",
            domain="outside_in",
            system_prompt=system_prompt,
        )

    def _build_user_message(self, context: dict) -> str:
        """Build outside-in analysis request from company context.

        Unlike other agents, this does NOT require VDR documents.
        It takes company name, sector, and region as inputs.
        """
        company_name = context.get("company_name", "Unknown Company")
        sector = context.get("sector", "Unknown Sector")
        region = context.get("region", "Australia")
        additional_context = context.get("additional_context", "")

        parts = [
            "OUTSIDE-IN ANALYSIS REQUEST",
            "=" * 50,
            f"\nTarget Company: {company_name}",
            f"Sector: {sector}",
            f"Region: {region}",
            "",
        ]

        if additional_context:
            parts.append(f"Additional Context:\n{additional_context}\n")

        # If any prior web research or scraped data is provided
        web_data = context.get("web_research", [])
        if web_data:
            parts.append("\nPUBLIC DATA GATHERED:\n")
            for item in web_data:
                source = item.get("source", "Unknown")
                content = item.get("content", "")
                parts.append(f"--- {source} ---\n{content}\n")

        parts.append(
            "\nUsing only publicly available information, provide a comprehensive "
            "outside-in assessment of this target company. Focus on building "
            "conviction (or flagging concerns) BEFORE data room access is granted."
        )
        return "\n".join(parts)
