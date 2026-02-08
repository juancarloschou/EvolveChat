"""
In-memory store for prompt tuning rules (LE2.2 — US3.4).
Orchestrator fetches rules via GET /rules and injects them into the system prompt.
"""

# Demo seed: rules can be added via POST /rules or loaded from config later
_DEFAULT_RULES = [
    "Prefer concise answers when the user asks short questions.",
    "If uncertain, say so instead of guessing.",
]


class RulesStore:
    """In-memory list of prompt rules. Thread-safe for single-process FastAPI."""

    def __init__(self, initial_rules: list[str] | None = None):
        self._rules: list[str] = list(initial_rules or _DEFAULT_RULES)

    def get_rules(self) -> list[str]:
        """Return current list of rules (copy)."""
        return list(self._rules)

    def add_rule(self, rule: str) -> None:
        """Append one rule. Ignore empty or whitespace-only."""
        r = (rule or "").strip()
        if r:
            self._rules.append(r)

    def clear(self) -> None:
        """Remove all rules (for tests)."""
        self._rules.clear()
