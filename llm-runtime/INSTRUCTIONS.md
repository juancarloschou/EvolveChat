# LLM Runtime — Development Instructions

- **Language:** Python; code and comments in English.
- **Weights:** Base model frozen; only LoRA adapters are loaded and switched. Never overwrite base weights in this repo.
- **Versioning:** Each adapter build should have a unique version (e.g. timestamp or git sha); support rollback to previous version.
- **Resource:** For 8 GB GPU, use quantization (e.g. 4-bit) and small LoRA rank to avoid OOM.
- **Security:** Do not execute user input as code; treat all inputs as data for the model.
