# Learning Engine — EvolveChat

Error classification, training example generation, LoRA/PEFT training, prompt tuning rules, and belief updates.

## Role

- **Error classifier:** Categorise feedback (e.g. reasoning, factual, ethical).
- **Example generator:** From (input, wrong output, feedback) → (input, desired output) for LoRA.
- **LoRA trainer:** Run PEFT/LoRA training on collected examples; output versioned adapter.
- **Prompt tuning:** Maintain rules (e.g. "avoid X", "prefer Y") for Orchestrator to inject.
- **Belief updates (optional):** Adjust confidence or propositions in Memory (semantic store).

## Stack

- **Python 3.10+**
- **PyTorch**, **PEFT** (e.g. HuggingFace), **transformers**
- **Datasets:** From Memory Engine (conversations + feedback)
- **Evaluation:** Simple test set or script before deploying adapter

## Structure (to be created)

```
learning-engine/
├── error-classifier/   # Classify feedback/errors
├── hypothesis-generator/  # Optional: generate alternatives
├── updater/            # LoRA training, prompt rules, belief updates
├── tests/
├── requirements.txt
├── Dockerfile
└── README.md (this file)
```

## Endpoints (LE2.2 — prompt tuning; LE2.1 — training examples; DX.3 — error memory)

| Method | Path | Description |
|--------|------|-------------|
| GET | /rules | Return current prompt tuning rules (list of strings). Orchestrator calls this (O2.3) and injects rules into the system prompt. |
| POST | /rules | (Optional) Add one rule (body: `{"rule": "string"}`). Demo and tests. |
| POST | /training-examples | Store a training example from negative feedback (LE2.1). Body: `input_context`, `wrong_output`, `desired_output`. Also appends an error memory entry (DX.3). |
| GET | /training-examples | Return recent training examples (query: `limit`). |
| GET | /learning/errors | Return error memory for admin (DX.3): list of `{ problem_signature, mistake, correction, learned, ts }`. Query: `limit`. |
| GET | /evolution | Return rules + rules_count for admin evolution panel (DX.2). |
| GET | /health | Health check. |

Rules are stored in memory by default (see `rules/store.py`). **Error memory (DX.3):** When a training example is added via POST /training-examples, an entry (problem_signature, mistake, correction, learned) is stored and exposed via GET /learning/errors. The api-gateway proxies this as GET /v1/admin/learning-errors; the admin UI shows "Error memory" in the Evolution section.

## LE2.3 — LoRA export bundle (Phase C)

Scripts in `training/`:

| Script | Purpose |
|--------|---------|
| `python -m training.train_lora` | Pulls `GET /training-examples`, writes `adapters/train.jsonl`, optionally prepares `output_dir` with **manifest.json** + copy of JSONL for offline GPU training. Use `--dry-run` in CI. |
| `python -m training.eval_gate` | Fails (exit 1) if `train.jsonl` has fewer than `--min-rows` lines before you promote a bundle. |

**llm-runtime:** `GET /adapters` lists subfolders under `ADAPTERS_DIR` that contain `manifest.json`. Full Ollama+LoRA merge is operator-specific; the bundle format is stable for tooling.

## Backlog

- **Epic 3:** US3.1 (feedback logging), US3.2 (training example), US3.3 (LoRA train), **US3.4 (prompt tuning) → LE2.2 ✅**
- **Epic 4:** US4.3 (emotional state)
- **Epic 5:** US5.2 (errors dashboard), US5.3 (LoRA/rollback data)

## LoRA training (LE2.3 — optional)

Script: **`updater/lora_train.py`**. Loads a frozen base model, adds LoRA, trains on examples (from LE2.1 or a JSON file), and saves a versioned adapter.

- **GPU:** ~8 GB VRAM recommended (see [LEARNING_AND_LORA.md](../docs/LEARNING_AND_LORA.md)).
- **Install training deps:** `pip install -r requirements-train.txt`
- **Input:** `--examples path/to/examples.json` (list of `input_context`, `wrong_output`, `desired_output`) or `--le-url http://localhost:5002` to fetch from GET /training-examples.
- **Output:** `--output-dir`/adapters/`<version>` (version = timestamp or `--version`).
- **Dry-run (no GPU):** `python -m updater.lora_train --dry-run --examples examples.json`

Example:

```bash
pip install -r requirements-train.txt
# With JSON file:
python -m updater.lora_train --examples examples.json --base-model TinyLlama/TinyLlama-1.1B-Chat-v1.0 --output-dir ./lora_output
# Or fetch from running Learning Engine:
python -m updater.lora_train --le-url http://localhost:5002 --output-dir ./lora_output
```

The resulting adapter can be loaded by llm-runtime (L2.1) for inference and rollback.

## Commands

```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 5002
pytest tests/
```

## Config

- Memory Engine URL, LLM/model path for training, GPU device, LoRA rank/alpha, output path for adapters.

## Docs

- [Learning and LoRA](../docs/LEARNING_AND_LORA.md)
- [Memory model](../docs/MEMORY_MODEL.md)
- [Architecture](../docs/ARCHITECTURE.md)
