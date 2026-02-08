# Learning Engine — Development Instructions

- **Language:** Python; code and comments in English.
- **Data:** Only use feedback and conversations from Memory Engine; anonymise or minimise PII in training data.
- **LoRA:** Base model frozen; train only adapters; version output (e.g. by timestamp); support rollback (previous version loadable by LLM Runtime).
- **Evaluation:** Run a small validation step after each training; do not deploy if metrics regress (define threshold).
- **Safety:** Do not learn from clearly harmful or policy-violating feedback; filter in error classifier.
