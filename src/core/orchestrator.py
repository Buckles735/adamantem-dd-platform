"""Pipeline orchestrator — manages agent execution across all phases."""

import asyncio
import json
import time
from pathlib import Path
from typing import Any

from core.agent_base import AgentResult
from config.settings import settings
from utils.audit import AuditLogger


class DDOrchestrator:
    """Orchestrates the due-diligence agent pipeline.

    Phases:
        0. Outside-In Analysis (sequential, pre-VDR)
        1. Ingestion (sequential)
        2. Classification (sequential)
        3. Domain agents (parallel)
        4a. AI Transformation Assessment (sequential)
        4b. Value Creation (sequential, consumes AI Transformation output)
        5. Deal-Breaker Detection (sequential)
        6. IC Summary (sequential)
    """

    def __init__(self):
        self.agents: dict[str, Any] = {}
        self.results: dict[str, AgentResult] = {}
        self.audit = AuditLogger()

    def register_agent(self, name: str, agent) -> None:
        """Register an agent for pipeline execution."""
        self.agents[name] = agent

    async def run_pipeline(
        self,
        vdr_path: str,
        company_name: str = "",
        sector: str = "",
        region: str = "Australia",
    ) -> dict:
        """Execute the full DD pipeline end-to-end."""
        pipeline_start = time.time()
        self.audit.log_pipeline_start(vdr_path)

        # ── Phase 0: Outside-In Analysis (pre-VDR) ──
        if "outside_in" in self.agents:
            print("\n[Phase 0] Running outside-in analysis (pre-VDR)...")
            outside_in_result = await self._run_agent(
                "outside_in",
                {
                    "company_name": company_name,
                    "sector": sector,
                    "region": region,
                },
            )
            self.results["outside_in"] = outside_in_result
            flags = len(outside_in_result.risk_flags)
            print(
                f"  Outside-in complete "
                f"(confidence: {outside_in_result.confidence_score:.2f}, "
                f"flags: {flags})"
            )

        # ── Phase 1: Ingestion ──
        print("\n[Phase 1] Running ingestion...")
        ingestion_result = await self._run_agent(
            "ingestion", {"vdr_path": vdr_path}
        )
        self.results["ingestion"] = ingestion_result
        print(f"  Processed {len(ingestion_result.findings.get('documents', []))} documents")

        # ── Phase 2: Classification ──
        print("\n[Phase 2] Running classification...")
        classification_result = await self._run_agent(
            "classification",
            {"documents": ingestion_result.findings.get("documents", [])},
        )
        self.results["classification"] = classification_result
        self._print_classification_summary(classification_result)

        # ── Phase 3: Domain Agents (Parallel) ──
        print("\n[Phase 3] Running domain agents in parallel...")
        domain_agents = [d for d in settings.domains if d in self.agents]

        domain_tasks = []
        for agent_name in domain_agents:
            context = {
                "documents": classification_result.findings.get(agent_name, []),
                "all_documents": ingestion_result.findings.get("documents", []),
            }
            domain_tasks.append(self._run_agent(agent_name, context))

        domain_results = await asyncio.gather(*domain_tasks, return_exceptions=True)

        for agent_name, result in zip(domain_agents, domain_results):
            if isinstance(result, Exception):
                print(f"  [ERROR] {agent_name}: {result}")
            else:
                self.results[agent_name] = result
                print(
                    f"  [OK] {agent_name} "
                    f"(confidence: {result.confidence_score:.2f}, "
                    f"flags: {len(result.risk_flags)})"
                )

        # ── Phase 4a: AI Transformation Assessment ──
        if "ai_transformation" in self.agents:
            print("\n[Phase 4a] Running AI transformation assessment...")
            ai_result = await self._run_agent(
                "ai_transformation",
                {
                    "documents": ingestion_result.findings.get("documents", []),
                    "prior_outputs": {
                        k: v.findings for k, v in self.results.items()
                    },
                },
            )
            self.results["ai_transformation"] = ai_result
            print(
                f"  AI opportunity: "
                f"confidence={ai_result.confidence_score:.2f}, "
                f"flags={len(ai_result.risk_flags)}"
            )

        # ── Phase 4b: Value Creation ──
        print("\n[Phase 4b] Running value-creation analysis...")
        vc_result = await self._run_agent(
            "value_creation",
            {"prior_outputs": {k: v.findings for k, v in self.results.items()}},
        )
        self.results["value_creation"] = vc_result

        # ── Phase 5: Deal-Breaker Detection ──
        print("\n[Phase 5] Running deal-breaker detection...")
        db_result = await self._run_agent(
            "deal_breaker",
            {
                "prior_outputs": {k: v.findings for k, v in self.results.items()},
                "risk_flags": self._collect_all_risk_flags(),
            },
        )
        self.results["deal_breaker"] = db_result

        # ── Phase 6: IC Summary ──
        print("\n[Phase 6] Generating IC summary...")
        ic_result = await self._run_agent(
            "ic_summary",
            {"prior_outputs": {k: v.findings for k, v in self.results.items()}},
        )
        self.results["ic_summary"] = ic_result

        # ── Wrap Up ──
        total_time = time.time() - pipeline_start
        total_tokens = sum(r.tokens_used for r in self.results.values())
        all_flags = self._collect_all_risk_flags()

        self.audit.log_pipeline_complete(total_time, self.results)
        self._save_results()

        print(f"\n{'=' * 60}")
        print("DUE DILIGENCE COMPLETE")
        print(f"{'=' * 60}")
        print(f"Agents run:   {len(self.results)}")
        print(f"Total tokens: {total_tokens:,}")
        print(f"Total time:   {total_time:.1f}s")
        print(f"Risk flags:   {len(all_flags)}")

        red_flags = [f for f in all_flags if f.get("severity") == "RED"]
        if red_flags:
            print(f"\n*** {len(red_flags)} RED FLAGS DETECTED ***")
            for flag in red_flags:
                print(f"  - [{flag.get('source_agent', '?')}] {flag.get('flag', flag.get('text', ''))}")

        return {
            "results": {k: v.findings for k, v in self.results.items()},
            "risk_flags": all_flags,
            "total_time": total_time,
            "token_usage": total_tokens,
        }

    async def _run_agent(self, name: str, context: dict) -> AgentResult:
        """Run a single agent with timeout handling."""
        if name not in self.agents:
            raise ValueError(f"Agent '{name}' not registered")

        agent = self.agents[name]
        loop = asyncio.get_event_loop()
        return await asyncio.wait_for(
            loop.run_in_executor(None, agent.run, context),
            timeout=settings.agent_timeout,
        )

    def _collect_all_risk_flags(self) -> list[dict]:
        """Collect and sort risk flags from all completed agents."""
        flags = []
        severity_order = {"RED": 0, "AMBER": 1, "GREEN": 2}

        for name, result in self.results.items():
            for flag in result.risk_flags:
                enriched = {**flag, "source_agent": name}
                flags.append(enriched)

        return sorted(flags, key=lambda f: severity_order.get(f.get("severity", "GREEN"), 3))

    def _print_classification_summary(self, result: AgentResult) -> None:
        """Print document classification breakdown."""
        findings = result.findings
        parts = []
        for domain in settings.domains:
            count = len(findings.get(domain, []))
            parts.append(f"{domain.title()}: {count}")
        print(f"  {' | '.join(parts)}")

    def _save_results(self) -> None:
        """Persist results to disk."""
        output_path = Path(settings.output_dir) / "reports"
        output_path.mkdir(parents=True, exist_ok=True)

        summary = {
            name: {
                "confidence_score": r.confidence_score,
                "risk_flag_count": len(r.risk_flags),
                "tokens_used": r.tokens_used,
                "execution_time": r.execution_time,
            }
            for name, r in self.results.items()
        }

        with open(output_path / "pipeline_summary.json", "w") as f:
            json.dump(summary, f, indent=2)
