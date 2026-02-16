"""Central configuration for the Adamantem DD Agent System."""

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent.parent


@dataclass
class Settings:
    """Configuration loaded from environment variables with sensible defaults."""

    # LLM
    anthropic_api_key: str = os.environ.get("ANTHROPIC_API_KEY", "")
    model: str = os.environ.get("MODEL", "claude-sonnet-4-5-20250929")
    max_tokens: int = int(os.environ.get("MAX_TOKENS", "8192"))
    temperature: float = 0.1

    # Vector DB
    vector_db_url: str = os.environ.get("VECTOR_DB_URL", "http://localhost:6333")
    embedding_model: str = "voyage-3"
    chunk_size: int = 1000
    chunk_overlap: int = 200

    # Orchestration
    max_retries: int = 3
    agent_timeout: int = int(os.environ.get("AGENT_TIMEOUT", "300"))
    confidence_threshold: float = float(
        os.environ.get("CONFIDENCE_THRESHOLD", "0.6")
    )

    # Storage
    data_dir: str = str(BASE_DIR / "data" / "sample_vdr")
    output_dir: str = str(BASE_DIR / "outputs")
    audit_log_path: str = str(BASE_DIR / "outputs" / "logs" / "audit.jsonl")
    prompts_dir: str = str(BASE_DIR / "src" / "prompts")

    # Domains
    domains: list = field(
        default_factory=lambda: [
            "financial",
            "commercial",
            "technology",
            "operations",
            "legal",
            "hr",
            "esg",
        ]
    )

    # Extended pipeline phases (outside core domain agents)
    pre_vdr_agents: list = field(
        default_factory=lambda: ["outside_in"]
    )
    post_domain_agents: list = field(
        default_factory=lambda: ["ai_transformation"]
    )


settings = Settings()
