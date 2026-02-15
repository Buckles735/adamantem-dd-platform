# Adamantem Capital — Agentic Due Diligence System

AI-powered due diligence automation for private equity. 18 specialist agents analyse your virtual data room in parallel, producing investment-committee-ready recommendations in minutes.

---

## Quick Start

### 1. View the Interactive Prototype (No Setup Required)

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/adamantem-dd-platform.git
cd adamantem-dd-platform

# Open the landing page
open index.html
# — or —
open prototype/app.html
```

The prototype is a self-contained HTML file. No server, no dependencies — just open in any modern browser.

### 2. Run the Python Backend

```bash
# Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set your API key
export ANTHROPIC_API_KEY="sk-ant-..."

# Run the pipeline
python src/run.py --vdr ./data/sample_vdr
```

---

## Project Structure

```
adamantem-dd-platform/
├── index.html                    # Landing page
├── README.md                     # This file
├── LICENSE                       # MIT License
├── requirements.txt              # Python dependencies
├── .gitignore                    # Git ignore rules
├── .env.example                  # Environment variable template
│
├── prototype/
│   └── app.html                  # Full interactive UI prototype
│
├── docs/
│   └── Agentic_Due_Diligence_System.docx  # Architecture document
│
├── src/
│   ├── run.py                    # Main entry point
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py           # Configuration
│   ├── core/
│   │   ├── __init__.py
│   │   ├── agent_base.py         # Base agent class
│   │   ├── orchestrator.py       # Pipeline orchestrator
│   │   └── rag.py                # RAG retrieval layer
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── ingestion.py          # Data room ingestion
│   │   ├── classification.py     # Document classification
│   │   ├── financial.py          # Financial analysis
│   │   ├── commercial.py         # Commercial analysis
│   │   ├── technology.py         # Technology diligence
│   │   ├── operations.py         # Operations diligence
│   │   ├── legal.py              # Legal diligence
│   │   ├── hr.py                 # HR & leadership
│   │   ├── esg.py                # ESG diligence
│   │   ├── value_creation.py     # Value-creation synthesis
│   │   ├── deal_breaker.py       # Deal-breaker detection
│   │   └── ic_summary.py         # IC report generation
│   ├── ingestion/
│   │   ├── __init__.py
│   │   ├── parsers.py            # Multi-format parsers
│   │   ├── chunker.py            # Document chunking
│   │   └── embedder.py           # Embedding generation
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── audit.py              # Audit logging
│   │   └── confidence.py         # Confidence scoring
│   └── prompts/
│       ├── financial.txt
│       ├── commercial.txt
│       ├── technology.txt
│       ├── operations.txt
│       ├── legal.txt
│       ├── hr.txt
│       ├── esg.txt
│       ├── value_creation.txt
│       ├── deal_breaker.txt
│       └── ic_summary.txt
│
├── data/
│   └── sample_vdr/               # Place sample documents here
│
└── outputs/
    ├── reports/                   # Generated IC reports
    └── logs/                      # Audit logs
```

---

## GitHub Setup Instructions

### Option A: Create a New Repository (Recommended)

```bash
# 1. Unzip the project
unzip adamantem-dd-platform.zip
cd adamantem-dd-platform

# 2. Initialise git
git init
git add .
git commit -m "Initial commit: Agentic DD system with prototype, docs, and Python backend"

# 3. Create the repo on GitHub (requires GitHub CLI)
gh repo create adamantem-dd-platform --private --source=. --push

# Or manually:
# - Go to https://github.com/new
# - Create a new private repository named "adamantem-dd-platform"
# - Then push:
git remote add origin https://github.com/YOUR_USERNAME/adamantem-dd-platform.git
git branch -M main
git push -u origin main
```

### Option B: Add to an Existing Repository

```bash
# Copy the contents into your existing repo
cp -r adamantem-dd-platform/* /path/to/your/repo/
cd /path/to/your/repo
git add .
git commit -m "Add: Agentic due diligence system"
git push
```

### Enable GitHub Pages (Optional — Host the Prototype)

```bash
# Push to GitHub first, then:
gh repo edit --enable-pages --pages-branch=main --pages-path=/

# Or manually:
# Settings → Pages → Source: Deploy from branch → Branch: main → Folder: / (root)
```

Your prototype will be live at: `https://YOUR_USERNAME.github.io/adamantem-dd-platform/`

---

## Configuration

Copy `.env.example` to `.env` and fill in your keys:

```bash
cp .env.example .env
```

| Variable | Description | Required |
|----------|-------------|----------|
| `ANTHROPIC_API_KEY` | Claude API key from console.anthropic.com | Yes |
| `VECTOR_DB_URL` | Pinecone/Weaviate endpoint | For production |
| `VOYAGE_API_KEY` | Voyage AI embedding API key | For production |

---

## How It Works

### Pipeline Phases

```
Phase 1 (Sequential)  → Ingestion Agent: Parse all VDR documents
Phase 2 (Sequential)  → Classification Agent: Tag documents by domain
Phase 3 (Parallel)    → 7 Domain Agents: Financial, Commercial, Tech, Ops, Legal, HR, ESG
Phase 4 (Sequential)  → Value-Creation Agent: Identify and size opportunities
Phase 5 (Sequential)  → Deal-Breaker Agent: Aggregate and assess all risks
Phase 6 (Sequential)  → IC Summary Agent: Generate final recommendation
```

### Technology Stack

| Layer | Technology |
|-------|-----------|
| LLM | Claude (Anthropic API) |
| Vector DB | Pinecone / Weaviate |
| Document Parsing | Unstructured.io + Tika |
| Orchestration | Python asyncio (Temporal.io for production) |
| Frontend | Static HTML/CSS/JS (React for production) |

---

## Development

```bash
# Run tests
pytest tests/ -v

# Run a single agent
python src/run.py --agent financial --vdr ./data/sample_vdr

# Run with verbose logging
python src/run.py --vdr ./data/sample_vdr --verbose

# Generate IC report only (using cached agent outputs)
python src/run.py --ic-only --deal harris-farm
```

---

## Security Notes

- All document processing happens locally or in your private cloud
- Claude API calls use zero data retention (no training on your data)
- API keys are never committed to the repository
- The `.gitignore` excludes `.env`, `data/`, and `outputs/` by default
- Role-based access control is designed into the architecture

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

Built for [Adamantem Capital](https://adamantem.com.au) | Powered by [Claude](https://anthropic.com)
