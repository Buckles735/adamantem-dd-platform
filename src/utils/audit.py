"""Audit logging for the DD system."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Optional


class AuditLogger:
    """Logs agent execution and system events to JSONL format."""

    def __init__(self, log_dir: str = "logs"):
        """Initialize the audit logger.
        
        Args:
            log_dir: Directory to store log files
        """
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.log_file = self.log_dir / "audit.jsonl"

    def _write_log(self, event: dict) -> None:
        """Write a single log event to the JSONL file.
        
        Args:
            event: Dictionary representing the log event
        """
        event["timestamp"] = datetime.utcnow().isoformat()
        with open(self.log_file, "a") as f:
            f.write(json.dumps(event) + "\n")

    def log_start(self, agent_name: str, context: dict[str, Any]) -> None:
        """Log the start of agent execution.
        
        Args:
            agent_name: Name of the agent starting
            context: Context dictionary passed to the agent
        """
        event = {
            "event_type": "agent_start",
            "agent_name": agent_name,
            "context_keys": list(context.keys()) if context else [],
        }
        self._write_log(event)

    def log_complete(self, agent_name: str, result: Any) -> None:
        """Log the completion of agent execution.
        
        Args:
            agent_name: Name of the agent that completed
            result: Result object returned by the agent
        """
        event = {
            "event_type": "agent_complete",
            "agent_name": agent_name,
            "execution_time": getattr(result, "execution_time", None),
            "tokens_used": getattr(result, "tokens_used", None),
            "confidence_score": getattr(result, "confidence_score", None),
        }
        self._write_log(event)

    def log_error(self, agent_name: str, error_message: str) -> None:
        """Log an error during agent execution.
        
        Args:
            agent_name: Name of the agent that encountered the error
            error_message: Error message
        """
        event = {
            "event_type": "agent_error",
            "agent_name": agent_name,
            "error_message": error_message,
        }
        self._write_log(event)

    def log_pipeline_start(self, pipeline_id: str, agent_sequence: list[str]) -> None:
        """Log the start of a pipeline execution.
        
        Args:
            pipeline_id: Unique identifier for the pipeline run
            agent_sequence: List of agents in the pipeline sequence
        """
        event = {
            "event_type": "pipeline_start",
            "pipeline_id": pipeline_id,
            "agent_sequence": agent_sequence,
            "agent_count": len(agent_sequence),
        }
        self._write_log(event)

    def log_pipeline_complete(
        self,
        pipeline_id: str,
        agent_results: dict[str, Any],
        total_execution_time: float,
        total_tokens: int,
    ) -> None:
        """Log the completion of a pipeline execution.
        
        Args:
            pipeline_id: Unique identifier for the pipeline run
            agent_results: Dictionary mapping agent names to their results
            total_execution_time: Total time spent running all agents
            total_tokens: Total tokens used across all agents
        """
        event = {
            "event_type": "pipeline_complete",
            "pipeline_id": pipeline_id,
            "agents_completed": list(agent_results.keys()),
            "agent_count": len(agent_results),
            "total_execution_time": total_execution_time,
            "total_tokens": total_tokens,
            "average_tokens_per_agent": total_tokens // len(agent_results) if agent_results else 0,
        }
        self._write_log(event)

    def read_logs(self, filter_event_type: Optional[str] = None) -> list[dict]:
        """Read audit logs from file.
        
        Args:
            filter_event_type: Optional event type to filter by
            
        Returns:
            List of log event dictionaries
        """
        if not self.log_file.exists():
            return []
        
        logs = []
        with open(self.log_file, "r") as f:
            for line in f:
                if line.strip():
                    log_entry = json.loads(line)
                    if filter_event_type is None or log_entry.get("event_type") == filter_event_type:
                        logs.append(log_entry)
        
        return logs
