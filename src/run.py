"""Main entry point for the DD system."""

import argparse
import json
import sys
from pathlib import Path
from typing import Optional
import uuid

from config.settings import settings
from core.orchestrator import Orchestrator
from agents.financial import FinancialAgent
from agents.commercial import CommercialAgent
from agents.technology import TechnologyAgent
from agents.operations import OperationsAgent
from agents.legal import LegalAgent
from agents.hr import HRAgent
from agents.esg import ESGAgent
from agents.outside_in import OutsideInAgent
from agents.ai_transformation import AITransformationAgent
from agents.value_creation import ValueCreationAgent
from agents.deal_breaker import DealBreakerAgent
from agents.ic_summary import ICSummaryAgent
from agents.ingestion import IngestionAgent
from agents.classification import ClassificationAgent


def create_agents() -> dict:
    """Create all domain agents.

    Returns:
        Dictionary mapping agent names to agent instances
    """
    agents = {
        "outside_in": OutsideInAgent(),
        "financial": FinancialAgent(),
        "commercial": CommercialAgent(),
        "technology": TechnologyAgent(),
        "operations": OperationsAgent(),
        "legal": LegalAgent(),
        "hr": HRAgent(),
        "esg": ESGAgent(),
        "ai_transformation": AITransformationAgent(),
        "ingestion": IngestionAgent(),
        "classification": ClassificationAgent(),
    }
    return agents


def create_full_pipeline() -> list[str]:
    """Get the full pipeline of agents in execution order.

    Returns:
        List of agent names in execution order
    """
    return [
        "outside_in",
        "ingestion",
        "classification",
        "financial",
        "commercial",
        "technology",
        "operations",
        "legal",
        "hr",
        "esg",
        "ai_transformation",
        "deal_breaker",
        "value_creation",
        "ic_summary",
    ]


def create_ic_only_pipeline() -> list[str]:
    """Get the IC-only pipeline (abbreviated analysis).
    
    Returns:
        List of agent names for IC-only execution
    """
    return [
        "ingestion",
        "classification",
        "financial",
        "deal_breaker",
        "ic_summary",
    ]


def load_vdr_documents(vdr_path: str) -> list[dict]:
    """Load documents from a VDR directory.
    
    Args:
        vdr_path: Path to the VDR directory
        
    Returns:
        List of document dictionaries with filename and content
    """
    from ingestion.parsers import DocumentParser
    
    vdr_path = Path(vdr_path)
    documents = []
    
    if not vdr_path.exists():
        print(f"Error: VDR path does not exist: {vdr_path}")
        return documents
    
    supported_extensions = {
        ".pdf", ".docx", ".doc", ".xlsx", ".xls", ".txt", ".md", ".eml", ".msg"
    }
    
    for file_path in sorted(vdr_path.rglob("*")):
        if file_path.is_file() and file_path.suffix.lower() in supported_extensions:
            content = DocumentParser.parse(file_path)
            if content:
                documents.append({
                    "filename": str(file_path.relative_to(vdr_path)),
                    "filepath": str(file_path),
                    "content": content,
                })
    
    return documents


def run_analysis(
    vdr_path: str,
    agent_name: Optional[str] = None,
    verbose: bool = False,
    ic_only: bool = False,
    company_name: str = "",
    sector: str = "",
    region: str = "Australia",
) -> dict:
    """Run due diligence analysis.

    Args:
        vdr_path: Path to VDR documents
        agent_name: Optional specific agent to run
        verbose: Enable verbose logging
        ic_only: Run only IC summary pipeline
        company_name: Target company name (for outside-in analysis)
        sector: Target company sector
        region: Target company region

    Returns:
        Dictionary with analysis results
    """
    pipeline_id = str(uuid.uuid4())
    
    if verbose:
        print(f"Starting DD Analysis Pipeline: {pipeline_id}")
        print(f"VDR Path: {vdr_path}")
    
    documents = load_vdr_documents(vdr_path)
    if not documents:
        print("Error: No documents found in VDR path")
        return {"error": "No documents found", "pipeline_id": pipeline_id}
    
    if verbose:
        print(f"Loaded {len(documents)} documents from VDR")
    
    agents = create_agents()
    
    if agent_name:
        if agent_name not in agents:
            print(f"Error: Unknown agent: {agent_name}")
            print(f"Available agents: {', '.join(agents.keys())}")
            return {"error": f"Unknown agent: {agent_name}", "pipeline_id": pipeline_id}
        
        pipeline_sequence = [agent_name]
    elif ic_only:
        pipeline_sequence = create_ic_only_pipeline()
    else:
        pipeline_sequence = create_full_pipeline()
    
    orchestrator = Orchestrator(agents, verbose=verbose)
    results = orchestrator.run_pipeline(
        pipeline_sequence=pipeline_sequence,
        context={"documents": documents},
        pipeline_id=pipeline_id,
    )
    
    return {
        "pipeline_id": pipeline_id,
        "status": "completed",
        "documents_processed": len(documents),
        "agents_executed": len(results),
        "results": {name: result.findings if hasattr(result, "findings") else result for name, result in results.items()},
    }


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Due Diligence Analysis System"
    )
    parser.add_argument(
        "--vdr",
        required=True,
        help="Path to VDR (Virtual Data Room) directory",
    )
    parser.add_argument(
        "--agent",
        help="Run specific agent only",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )
    parser.add_argument(
        "--ic-only",
        action="store_true",
        help="Run only IC summary pipeline",
    )
    parser.add_argument(
        "--company",
        default="",
        help="Target company name (for outside-in analysis)",
    )
    parser.add_argument(
        "--sector",
        default="",
        help="Target company sector",
    )
    parser.add_argument(
        "--region",
        default="Australia",
        help="Target company region (default: Australia)",
    )

    args = parser.parse_args()

    try:
        results = run_analysis(
            vdr_path=args.vdr,
            agent_name=args.agent,
            verbose=args.verbose,
            ic_only=args.ic_only,
            company_name=args.company,
            sector=args.sector,
            region=args.region,
        )
        
        print(json.dumps(results, indent=2))
        return 0
    
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
