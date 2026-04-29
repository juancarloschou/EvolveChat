# LLM Runtime — EvolveChat

Inference for the base model and LoRA adapters. Runs on local GPU (e.g. 8 GB) or cloud.

## Role

- **Inference:** Accept prompt (and optional adapter version); return generated text.
- **Adapters:** Load LoRA weights by version; list available versions.
- **Safety:** Optional pre/post filters (e.g. block harmful output).
- **Confidence (optional):** Expose uncertainty or logits for Orchestrator/Learning Engine.

## Stack

- **PyTorch**; **Ollama** or **vLLM** or **HuggingFace** + bitsandbytes for 8 GB
- **PEFT/LoRA** for adapter loading
- **Model:** e.g. Mistral 7B quantized (recommended for 8 GB GPU)

## Structure (to be created)

```
llm-runtime/
├── model/        # Load base model, quantization config
├── adapters/     # Load and switch LoRA by version
├── training/    # Scripts for LoRA training (or link to learning-engine)
├── Dockerfile
└── README.md (this file)
```

## Backlog

- **Epic 1:** Inference endpoint for Orchestrator (US1.1)
- **Epic 3:** US3.3 (LoRA update without changing base)
- **Epic 5:** US5.3 (version/rollback support)
- **Epic 6:** Containerised; GPU passthrough for local

## Commands (placeholder)

- Start server (Ollama/vLLM/custom): see tool-specific docs.
- Training: typically in `learning-engine/`; this module loads the resulting adapters.

## Config

- Model path, adapter path, device (cuda), max tokens, temperature from env or config.

## Docs

- [Learning and LoRA](../docs/LEARNING_AND_LORA.md)
- [Architecture](../docs/ARCHITECTURE.md)
- [Local model matrix (under 10B) — LM3.2](docs/MODEL_MATRIX_LOCAL_UNDER_10B.md)
- [Ollama benchmark gate — LM3.3](../deployment/docs/OLLAMA_BENCHMARK_GATE.md)
