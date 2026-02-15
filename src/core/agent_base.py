"""Base agent class for the DD system. All domain agents inherit from this."""

import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import anthropic

from config.settings import settings
from utils.audit import AuditLogger


@dataclass
class AgentResult:
    """Standardised output from any agent."""

    agent_name: str
    domain: str
    findings: dict
    risk_flags: list[dict] = field(default_factory=list)
    confidence_score: float = 0.0
    sources: list[str] = field(default_factory=list)
    execution_time: float = 0.0
    tokens_used: int = 0


class BaseAgent:
    """Base class for all due-diligence agents.

    Subclass this and override `_build_user_message` for domain-specific context.
    System prompts are loaded from the `prompts/` directory by default.
    """

    def __init__(self, name: str, domain: str, system_prompt: str | None = None):
        self.name = name
        self.domain = domain
        self.client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
        self.audit = AuditLogger()

        # Load prompt from file or use provided string
        if system_prompt:
            self.system_prompt = system_prompt
        else:
            prompt_path = Path(settings.prompts_dir) / f"{domain}.txt"
            if prompt_path.exists():
                self.system_prompt = prompt_path.read_text()
            else:
                self.system_prompt = f"You are a {domain} analysis agent for private equity due diligence."

    def run(self, context: dict[str, Any]) -> AgentResult:
        """Execute the agent with the given context."""
        start_time = time.time()
        self.audit.log_start(self.name, context)

        try:
            user_message = self._build_user_message(context)

            response = self.client.messages.create(
                model=settings.model,
                max_tokens=settings.max_tokens,
                temperature=settings.temperature,
                system=self.system_prompt,
                messages=[{"role": "user", "content": user_message}],
            )

            raw_output = response.content[0].text
            findings = self._parse_output(raw_output)

            result = AgentResult(
                agent_name=self.name,
                domain=self.domain,
                findings=findings,
                risk_flags=findings.get("risk_flags", []),
                confidence_score=findings.get("confidence_score", 0.0),
                sources=findings.get("sources", []),
                execution_time=time.time() - start_time,
                tokens_used=response.usage.input_tokens + response.usage.output_tokens,
            )

            self.audit.log_complete(self.name, result)
            return result

        except Exception as e:
            self.audit.log_error(self.name, str(e))
            raise

    def _build_user_message(self, context: dict) -> str:
        """Build the user message from context. Override in subclasses for specifics."""
        documents = context.get("documents", [])
        prior_outputs = context.get("prior_outputs", {})

        parts = ["DOCUMENTS FOR ANALYSIS:\n"]
        for doc in documents:
            parts.append(f"--- {doc['filename']} ---\n{doc['content']}\n")

        if prior_outputs:
            parts.append("\nPRIOR AGENT OUTPUTS:\n")
            for agent_name, output in prior_outputs.items():
                parts.append(f"--- {agent_name} ---\n{json.dumps(output, indent=2)}\n")

        parts.append("\nAnalyse the above documents and provide your structured assessment.")
        return "\n".join(parts)

    def _parse_output(self, raw: str) -> dict:
        """Parse Claude's output, extracting JSON if present."""
        try:
            start = raw.index("{")
            end = raw.rindex("}") + 1
            return json.loads(raw[start:end])
        except (ValueError, json.JSONDecodeError):
            return {"raw_output": raw, "confidence_score": 0.5}
