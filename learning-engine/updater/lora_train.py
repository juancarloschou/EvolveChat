"""
LE2.3 — LoRA training script.
Load frozen base model, add LoRA, train on examples (from LE2.1 or JSON), save versioned adapter.
Minimal validation (loss). Requires ~8 GB GPU. See docs/LEARNING_AND_LORA.md.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def load_examples_from_file(path: str) -> list[dict]:
    """Load training examples from a JSON file. Each item: input_context, wrong_output, desired_output."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and "examples" in data:
        return data["examples"]
    raise ValueError("JSON must be a list of examples or { \"examples\": [...] }")


def load_examples_from_api(base_url: str, limit: int = 100) -> list[dict]:
    """Fetch training examples from Learning Engine GET /training-examples."""
    try:
        import httpx
    except ImportError:
        raise ImportError("httpx required for --le-url; install with pip install httpx") from None
    url = f"{base_url.rstrip('/')}/training-examples"
    r = httpx.get(url, params={"limit": limit}, timeout=30.0)
    r.raise_for_status()
    data = r.json()
    return data.get("examples", [])


def build_text_pairs(examples: list[dict]) -> list[tuple[str, str]]:
    """Convert (input_context, wrong_output, desired_output) into (instruction, target) for SFT."""
    pairs = []
    for ex in examples:
        inp = ex.get("input_context", "")
        desired = ex.get("desired_output", "")
        if not inp.strip():
            continue
        # Format: instruction is context + question; target is desired output
        instruction = inp.strip()
        target = desired.strip() or ex.get("wrong_output", "").strip()
        pairs.append((instruction, target))
    return pairs


def run_dry_run(examples: list[dict], base_model: str, output_dir: str) -> None:
    """Validate config and data without loading model or training."""
    pairs = build_text_pairs(examples)
    print(f"[dry-run] Base model: {base_model}")
    print(f"[dry-run] Output dir: {output_dir}")
    print(f"[dry-run] Examples: {len(examples)} -> {len(pairs)} instruction/target pairs")
    if len(pairs) == 0:
        print("[dry-run] WARNING: no valid pairs; add examples with input_context and desired_output.")
    else:
        print(f"[dry-run] Sample: instruction={pairs[0][0][:80]}... target={pairs[0][1][:80]}...")


def run_training(
    examples: list[dict],
    base_model: str,
    output_dir: str,
    version: str | None,
    lora_r: int,
    lora_alpha: int,
    epochs: int,
    batch_size: int,
) -> str:
    """Load base model, apply LoRA, train on examples, save versioned adapter. Returns adapter path."""
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from peft import LoraConfig, TaskType, get_peft_model

    pairs = build_text_pairs(examples)
    if not pairs:
        raise ValueError("No valid training pairs; need input_context and desired_output (or wrong_output).")

    version = version or datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    adapter_path = Path(output_dir) / "adapters" / version
    adapter_path.mkdir(parents=True, exist_ok=True)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cpu":
        print("WARNING: No CUDA; training on CPU will be slow. 8 GB GPU recommended (LEARNING_AND_LORA).")

    tokenizer = AutoTokenizer.from_pretrained(base_model, trust_remote_code=True)
    model = AutoModelForCausalLM.from_pretrained(
        base_model,
        torch_dtype=torch.bfloat16 if device == "cuda" else torch.float32,
        device_map="auto" if device == "cuda" else None,
        trust_remote_code=True,
    )
    if device == "cpu":
        model = model.to(device)

    lora_config = LoraConfig(
        task_type=TaskType.CAUSAL_LM,
        inference_mode=False,
        r=lora_r,
        lora_alpha=lora_alpha,
        lora_dropout=0.1,
        target_modules=["q_proj", "v_proj"],
    )
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()

    # Minimal training: tokenize pairs and run a few steps
    from torch.utils.data import Dataset

    class PairsDataset(Dataset):
        def __init__(self, pairs, tokenizer, max_length=512):
            self.pairs = pairs
            self.tokenizer = tokenizer
            self.max_length = max_length

        def __len__(self):
            return len(self.pairs)

        def __getitem__(self, i):
            instr, target = self.pairs[i]
            text = f"### Instruction:\n{instr}\n\n### Response:\n{target}"
            out = self.tokenizer(
                text,
                truncation=True,
                max_length=self.max_length,
                padding="max_length",
                return_tensors="pt",
            )
            out["labels"] = out["input_ids"].clone()
            return {k: v.squeeze(0) for k, v in out.items()}

    dataset = PairsDataset(pairs, tokenizer)
    from torch.utils.data import DataLoader

    dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-5)

    model.train()
    total_steps = min(epochs * (len(dataset) // batch_size or 1), 100)
    step = 0
    for epoch in range(epochs):
        for batch in dataloader:
            if step >= total_steps:
                break
            inputs = {k: v.to(model.device) for k, v in batch.items() if k in ("input_ids", "attention_mask", "labels")}
            outputs = model(**inputs)
            loss = outputs.loss
            loss.backward()
            optimizer.step()
            optimizer.zero_grad()
            if step % 10 == 0:
                print(f"  step {step} loss={loss.item():.4f}")
            step += 1
        if step >= total_steps:
            break

    model.save_pretrained(str(adapter_path))
    tokenizer.save_pretrained(str(adapter_path))
    print(f"Adapter saved to {adapter_path}")
    return str(adapter_path)


def main() -> int:
    parser = argparse.ArgumentParser(description="LE2.3 LoRA training: base model + examples -> versioned adapter.")
    parser.add_argument("--examples", type=str, help="Path to JSON file with training examples (list or { \"examples\": [...] })")
    parser.add_argument("--le-url", type=str, help="Learning Engine base URL to fetch GET /training-examples")
    parser.add_argument("--limit", type=int, default=100, help="Max examples when using --le-url")
    parser.add_argument("--base-model", type=str, default="TinyLlama/TinyLlama-1.1B-Chat-v1.0", help="HuggingFace model id (default: TinyLlama for small GPU)")
    parser.add_argument("--output-dir", type=str, default="./lora_output", help="Directory for adapters/version")
    parser.add_argument("--version", type=str, default=None, help="Adapter version (default: timestamp)")
    parser.add_argument("--lora-r", type=int, default=8, help="LoRA rank")
    parser.add_argument("--lora-alpha", type=int, default=32, help="LoRA alpha")
    parser.add_argument("--epochs", type=int, default=1, help="Training epochs")
    parser.add_argument("--batch-size", type=int, default=2, help="Batch size")
    parser.add_argument("--dry-run", action="store_true", help="Only validate args and data; do not train")
    args = parser.parse_args()

    if args.examples:
        examples = load_examples_from_file(args.examples)
    elif args.le_url:
        examples = load_examples_from_api(args.le_url, limit=args.limit)
    else:
        # Demo: create one minimal example so script can run end-to-end
        examples = [
            {"input_context": "What is 2+2?", "wrong_output": "3", "desired_output": "4"},
        ]
        print("No --examples or --le-url; using one demo example. For real training, pass --examples <file> or --le-url <LE base URL>.")

    if args.dry_run:
        run_dry_run(examples, args.base_model, args.output_dir)
        return 0

    try:
        path = run_training(
            examples=examples,
            base_model=args.base_model,
            output_dir=args.output_dir,
            version=args.version,
            lora_r=args.lora_r,
            lora_alpha=args.lora_alpha,
            epochs=args.epochs,
            batch_size=args.batch_size,
        )
        print(f"Done. Adapter at {path}")
        return 0
    except Exception as e:
        print(f"Training failed: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
