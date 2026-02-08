"""
Unit tests for LE2.3 LoRA training script (dry-run and data loading only; no GPU).
"""
import json
import tempfile
from pathlib import Path

import pytest

# Import from updater module (script runs as __main__ or via -m)
from updater.lora_train import build_text_pairs, load_examples_from_file, run_dry_run


def test_load_examples_from_file_list(tmp_path: Path) -> None:
    """Load examples from JSON list."""
    path = tmp_path / "examples.json"
    path.write_text(
        json.dumps([
            {"input_context": "Q?", "wrong_output": "bad", "desired_output": "good"},
            {"input_context": "Q2?", "wrong_output": "x", "desired_output": "y"},
        ]),
        encoding="utf-8",
    )
    examples = load_examples_from_file(str(path))
    assert len(examples) == 2
    assert examples[0]["desired_output"] == "good"


def test_load_examples_from_file_object_with_examples_key(tmp_path: Path) -> None:
    """Load examples from JSON object with 'examples' key (same as GET /training-examples)."""
    path = tmp_path / "examples.json"
    path.write_text(
        json.dumps({
            "examples": [
                {"input_context": "A?", "wrong_output": "w", "desired_output": "d", "ts": "2026-01-01T00:00:00Z"},
            ],
        }),
        encoding="utf-8",
    )
    examples = load_examples_from_file(str(path))
    assert len(examples) == 1
    assert examples[0]["input_context"] == "A?"


def test_build_text_pairs() -> None:
    """Convert store format to instruction/target pairs."""
    examples = [
        {"input_context": "What is 2+2?", "wrong_output": "3", "desired_output": "4"},
        {"input_context": "  ", "wrong_output": "x", "desired_output": "y"},
    ]
    pairs = build_text_pairs(examples)
    assert len(pairs) == 1
    assert pairs[0][0] == "What is 2+2?"
    assert pairs[0][1] == "4"


def test_build_text_pairs_fallback_to_wrong_output() -> None:
    """When desired_output is empty, use wrong_output as target."""
    examples = [{"input_context": "Q?", "wrong_output": "fallback", "desired_output": ""}]
    pairs = build_text_pairs(examples)
    assert len(pairs) == 1
    assert pairs[0][1] == "fallback"


def test_dry_run_does_not_raise() -> None:
    """Dry run validates args and data without loading model."""
    examples = [{"input_context": "Q?", "wrong_output": "a", "desired_output": "b"}]
    run_dry_run(examples, "TinyLlama/TinyLlama-1.1B-Chat-v1.0", "./out")


def test_dry_run_empty_examples() -> None:
    """Dry run with no valid pairs reports warning but does not raise."""
    examples = [{"input_context": "  ", "wrong_output": "x", "desired_output": "y"}]
    run_dry_run(examples, "model", "./out")
