# Learning from Errors and LoRA

Supporting document for Epic 3 and the Learning Engine.

## Goal

The chatbot improves when users give explicit feedback (e.g. 👍/👎) or when errors are detected. Updates are applied in two ways:

1. **Prompt tuning** — Immediate; no weight change; Orchestrator injects corrective instructions.
2. **LoRA (adapters)** — Offline training on collected examples; only small adapter weights change; base model frozen.

## Flow

```
User feedback (e.g. 👎) → Orchestrator logs → Learning Engine
  → Error classification → Training example generation
  → LoRA training (batch) → Validation → Deploy adapter / rollback
```

Prompt tuning uses the same feedback to build rules that the Orchestrator adds to the prompt (e.g. "avoid X", "prefer Y") without touching the model.

## Technical notes

- **Base model:** Frozen (e.g. Mistral 7B quantized for 8 GB GPU).
- **LoRA:** Low-rank matrices; train with PyTorch/PEFT; version and store per run (see **LE2.3** script in `learning-engine/updater/lora_train.py`).
- **Evaluation:** Compare new adapter vs previous on a small test set; **rollback if worse.** LoRA can degrade output (overfitting, noisy examples, drift from identity); validation and rollback are the mitigation. See risk analysis in [ARCHITECT_DESIGN_REVIEW_AND_RISKS.md](ARCHITECT_DESIGN_REVIEW_AND_RISKS.md) §2.4.
- **Safety:** Values and guardrails applied before and after generation; no learning from clearly harmful content.

### LE2.3 — LoRA training script

- **Script:** `learning-engine/updater/lora_train.py`. Install deps: `pip install -r requirements-train.txt` (torch, peft, transformers, accelerate).
- **GPU:** ~8 GB VRAM recommended for training (e.g. TinyLlama 1.1B; larger models need more or quantized).
- **Input:** Training examples from LE2.1 (JSON file or `--le-url` to Learning Engine GET /training-examples).
- **Output:** Versioned adapter under `output_dir/adapters/<version>/`; loadable by llm-runtime (L2.1) for inference and rollback.

## References

- Backlog: Epic 3 (US3.1–US3.4)
- Module: `learning-engine/`
- Architecture: Update Engine and Learning Engine in ARCHITECTURE.md
