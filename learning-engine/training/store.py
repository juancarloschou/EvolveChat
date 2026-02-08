"""
Training examples store (LE2.1 — US3.2).
From negative feedback: (input_context, wrong_output, desired_output).
Error memory (DX.3): problem_signature, mistake, correction, learned.
"""
from datetime import datetime, timezone
from typing import Any


class TrainingExample:
    def __init__(
        self,
        input_context: str,
        wrong_output: str,
        desired_output: str = "",
        ts: str | None = None,
    ):
        self.input_context = input_context
        self.wrong_output = wrong_output
        self.desired_output = desired_output or "To be refined"
        self.ts = ts or datetime.now(timezone.utc).isoformat()

    def to_dict(self) -> dict[str, Any]:
        return {
            "input_context": self.input_context,
            "wrong_output": self.wrong_output,
            "desired_output": self.desired_output,
            "ts": self.ts,
        }


class ErrorMemoryEntry:
    """DX.3 — error signature for admin visibility."""

    def __init__(
        self,
        problem_signature: str,
        mistake: str,
        correction: str,
        learned: bool = True,
        ts: str | None = None,
    ):
        self.problem_signature = problem_signature
        self.mistake = mistake
        self.correction = correction
        self.learned = learned
        self.ts = ts or datetime.now(timezone.utc).isoformat()

    def to_dict(self) -> dict[str, Any]:
        return {
            "problem_signature": self.problem_signature,
            "mistake": self.mistake,
            "correction": self.correction,
            "learned": self.learned,
            "ts": self.ts,
        }


class TrainingStore:
    """In-memory store for training examples and error memory (LE2.1, DX.3)."""

    def __init__(self):
        self._examples: list[TrainingExample] = []
        self._error_memory: list[ErrorMemoryEntry] = []

    def add_example(self, input_context: str, wrong_output: str, desired_output: str = "") -> TrainingExample:
        ex = TrainingExample(input_context, wrong_output, desired_output)
        self._examples.append(ex)
        return ex

    def get_examples(self, limit: int = 100) -> list[dict[str, Any]]:
        return [e.to_dict() for e in self._examples[-limit:]]

    def add_error_memory(
        self,
        problem_signature: str,
        mistake: str,
        correction: str,
        learned: bool = True,
    ) -> ErrorMemoryEntry:
        entry = ErrorMemoryEntry(problem_signature, mistake, correction, learned)
        self._error_memory.append(entry)
        return entry

    def get_error_memory(self, limit: int = 100) -> list[dict[str, Any]]:
        return [e.to_dict() for e in self._error_memory[-limit:]]
