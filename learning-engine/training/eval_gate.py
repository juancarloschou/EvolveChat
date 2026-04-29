#!/usr/bin/env python3
"""
Eval gate for LoRA bundles (Phase C): require minimum curated examples before deploy.

Exit 0 if OK, 1 if below threshold.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("bundle_dir", type=Path, help="Directory with train.jsonl and manifest.json")
    p.add_argument("--min-rows", type=int, default=3)
    args = p.parse_args()

    jsonl = args.bundle_dir / "train.jsonl"
    if not jsonl.is_file():
        print(f"Missing {jsonl}", file=sys.stderr)
        return 1
    rows = sum(1 for _ in jsonl.open(encoding="utf-8") if _.strip())
    if rows < args.min_rows:
        print(f"FAIL: {rows} rows < min_rows {args.min_rows}", file=sys.stderr)
        return 1
    manifest_path = args.bundle_dir / "manifest.json"
    manifest = {}
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["eval_gate"] = {"passed": True, "rows": rows}
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"OK: eval gate passed ({rows} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
