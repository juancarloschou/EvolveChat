#!/usr/bin/env python3
"""
LE2.3 — Export curated training data for LoRA / PEFT (Phase C).

Fetches examples from the Learning Engine, writes JSONL, optionally prepares an **adapter bundle**
(manifest + copy of JSONL) for offline GPU training. Full PyTorch training is environment-specific;
this script stays dependency-light for CI (`--dry-run`).

Usage:
  python -m training.train_lora --learning-url http://localhost:5002 --dry-run
  python -m training.train_lora --learning-url http://localhost:5002 --output-dir ./out_adapter
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen


def fetch_examples(learning_url: str, limit: int) -> list[dict]:
    base = learning_url.rstrip("/")
    with urlopen(f"{base}/training-examples?limit={limit}") as r:
        data = json.loads(r.read().decode())
    return list(data.get("examples") or [])


def examples_to_jsonl(examples: list[dict], path: Path) -> int:
    """Instruction-style JSONL for SFT / DPO-style pipelines."""
    n = 0
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for ex in examples:
            inp = (ex.get("input_context") or "").strip()
            wrong = (ex.get("wrong_output") or "").strip()
            desired = (ex.get("desired_output") or "").strip() or (
                "Improve the answer: be specific, honest, and aligned with user values."
            )
            if not inp:
                continue
            line = {
                "instruction": "Given the user question, produce a better assistant answer than the flawed one.",
                "input": f"User:\n{inp}\n\nFlawed assistant reply:\n{wrong}",
                "output": desired,
            }
            f.write(json.dumps(line, ensure_ascii=False) + "\n")
            n += 1
    return n


def write_adapter_bundle(jsonl_path: Path, output_dir: Path, base_model: str, example_count: int) -> None:
    """Prepare folder for LoRA: JSONL + manifest (llm-runtime can list versions from these folders)."""
    output_dir.mkdir(parents=True, exist_ok=True)
    dest_jsonl = output_dir / "train.jsonl"
    shutil.copyfile(jsonl_path, dest_jsonl)
    manifest = {
        "base_model": base_model,
        "format": "instruction_jsonl",
        "example_count": example_count,
        "source_jsonl": str(dest_jsonl),
        "notes": "Run PEFT/LoRA locally with torch; eval gate: min_examples before deploy (see training/eval_gate.py).",
    }
    (output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def main() -> int:
    p = argparse.ArgumentParser(description="Export training JSONL from Learning Engine (LE2.3)")
    p.add_argument("--learning-url", default="http://localhost:5002")
    p.add_argument("--limit", type=int, default=200)
    p.add_argument("--output-dir", type=Path, default=Path("./adapters/out"))
    p.add_argument("--jsonl", type=Path, default=Path("./adapters/train.jsonl"))
    p.add_argument("--base-model", default="mistralai/Mistral-7B-Instruct-v0.2")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    try:
        examples = fetch_examples(args.learning_url, args.limit)
    except URLError as e:
        print(f"Cannot reach learning engine: {e}", file=sys.stderr)
        return 1

    n = examples_to_jsonl(examples, args.jsonl)
    print(f"Wrote {n} JSONL rows to {args.jsonl} (from {len(examples)} raw examples)")

    if args.dry_run:
        print("[dry-run] Skipping adapter bundle write.")
        return 0

    write_adapter_bundle(args.jsonl, args.output_dir, args.base_model, n)
    print(f"Adapter bundle prepared at {args.output_dir} (manifest + train.jsonl).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
