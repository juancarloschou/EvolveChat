# EvolveChat

Evolutive AI chatbot that learns from user feedback, maintains persistent memory, and develops identity, values, and functional emotions. PMV (Minimum Viable Product) for a commercially viable cognitive system.

## Vision

A chatbot that:
- Converses naturally and coherently
- **Learns from its errors** (prompt tuning + LoRA)
- Maintains **persistent memory** (episodic, semantic, identity)
- Exhibits **identity**, **values**, and **moral** behaviour
- Shows **functional emotions** (doubt, confidence, curiosity) for better UX
- Evolves cognitively within safe boundaries

## Repository Structure (Monorepo)

```
EvolveChat/
├── frontend/           # React Web/Mobile App
├── api-gateway/        # ASP.NET Core
├── orchestrator/       # Python FastAPI / .NET Worker
├── llm-runtime/        # PyTorch / Ollama / vLLM
├── memory-engine/      # MongoDB, SQL, Vector DB
├── learning-engine/    # Python / LoRA / PEFT
├── deployment/         # Docker / K8s / Azure scripts
├── docs/               # Technical docs, backlog, agent tasks
├── .cursor/rules/      # Cursor agent rules (auto-applied by path)
├── AGENTS.md           # How Cursor agents work in this repo
└── PROJECT_INSTRUCTIONS.md
```

Each module is a **subproject** with its own technology stack, tests, and CI/CD pipeline. Develop and test locally (e.g. 8 GB GPU) and scale to production later.

## Stack

| Layer           | Technology                    |
|----------------|-------------------------------|
| Frontend       | React                         |
| API            | ASP.NET Core                  |
| Orchestrator   | Python FastAPI or .NET Worker |
| LLM            | PyTorch, Ollama, vLLM         |
| Memory         | MongoDB, SQL, Qdrant/FAISS   |
| Learning       | Python, PyTorch, LoRA/PEFT    |
| Deployment     | Docker, Kubernetes, Azure     |

## Architecture

The system follows a **layered flow**: User → Frontend → API Gateway → Orchestrator → LLM Runtime and Memory/Learning. The **cognitive core** (Orchestrator + Memory Engine + Learning Engine) handles identity, values, episodic and semantic memory, prompt tuning from feedback, and optional LoRA evolution.

| Layer | Role |
|-------|------|
| **Frontend** | Chat UI, feedback (👍/👎), admin; calls API Gateway only. |
| **API Gateway** | Single entry point; routes to Orchestrator, Memory, Learning Engine. |
| **Orchestrator** | Builds prompt (identity + values + rules + history), calls LLM, stores turns; optional post-filter. |
| **LLM Runtime** | Inference (Ollama / vLLM); base model + optional LoRA adapters. |
| **Memory Engine** | Episodic (conversations), identity (PostgreSQL), feedback log; optional vector store. |
| **Learning Engine** | Rules from feedback, training examples, error memory; optional LoRA training. |

**Full design:** data flow, cognitive model, contracts, and demo simplifications are in **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)**.

## Quick Start

1. **Local dev**: See [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md)
2. **Architecture**: See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
3. **Backlog**: See [docs/BACKLOG.md](docs/BACKLOG.md)
4. **Demo timeline**: 2-week functional demo; see [docs/CRONOGRAMA_DEMO.md](docs/CRONOGRAMA_DEMO.md)
5. **Objectives & progress (JPO)**: See [docs/JPO_PROJECT_RATIONALE.md](docs/JPO_PROJECT_RATIONALE.md)
6. **Documentation role**: Technical docs, tests, traceability, ethics — see [docs/DOCUMENTATION_AGENT_ROLE.md](docs/DOCUMENTATION_AGENT_ROLE.md) and [docs/ETHICS_AND_TRACEABILITY.md](docs/ETHICS_AND_TRACEABILITY.md)

## Cursor Agent Automation

- **docs/DEMO_PATH.md** — **Start here for the demo:** phased steps (spine → memory → feedback → learning → admin → Docker) with **copy-paste prompts** for Cursor.
- **AGENTS.md** — How agents work: which docs to read, where to implement each Epic, checklist.
- **docs/AGENT_TASKS.md** — Step-by-step task breakdown per User Story (for any Epic).
- **.cursor/rules/** — Conventions per module (auto-applied when editing files in that folder).

## Key Dependencies

- **Orchestrator** depends on LLM Runtime and Memory Engine
- **Learning Engine** depends on Memory Engine and Orchestrator feedback
- **Frontend** depends on API Gateway, which depends on Orchestrator and Memory Engine
- **CI/CD** requires containerization of each module and this monorepo root

## License & Ethics

- No AGI claims; product is an evolutive chatbot with learning and identity
- Values: do not harm, do not manipulate, respect human autonomy, prioritise wellbeing
- Guardrails, human oversight, and auditability are required
