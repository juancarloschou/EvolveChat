"""
Learning Engine — Prompt tuning (LE2.2), training examples (LE2.1), error memory (DX.3).
Exposes GET /rules for Orchestrator; POST /training-examples from feedback; GET /learning/errors for admin.
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from pydantic import BaseModel

from rules.store import RulesStore
from training.store import TrainingStore


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.rules_store = RulesStore()
    app.state.training_store = TrainingStore()
    yield


app = FastAPI(title="EvolveChat Learning Engine", version="0.1.0", lifespan=lifespan)


class RulesResponse(BaseModel):
    """Response for GET /rules."""

    rules: list[str]


class AddRuleRequest(BaseModel):
    """Body for POST /rules (optional, for demo and tests)."""

    rule: str


@app.get("/rules", response_model=RulesResponse)
async def get_rules():
    """Return current prompt tuning rules for Orchestrator (O2.3)."""
    store: RulesStore = app.state.rules_store
    return RulesResponse(rules=store.get_rules())


@app.post("/rules", status_code=201)
async def add_rule(body: AddRuleRequest):
    """Add one prompt rule (demo and tests)."""
    store: RulesStore = app.state.rules_store
    store.add_rule(body.rule)
    return {"added": True}


@app.get("/health")
async def health():
    return {"status": "healthy"}


# --- LE2.1: Training examples from negative feedback ---


class TrainingExampleRequest(BaseModel):
    """Body for POST /training-examples (from orchestrator when user sends 👎)."""
    input_context: str
    wrong_output: str
    desired_output: str = ""


class TrainingExampleItem(BaseModel):
    input_context: str
    wrong_output: str
    desired_output: str
    ts: str


@app.post("/training-examples", status_code=201)
async def add_training_example(body: TrainingExampleRequest):
    """Store a training example from negative feedback (LE2.1). Optionally add a derived rule."""
    store = app.state.training_store
    rules = app.state.rules_store
    ex = store.add_example(
        input_context=body.input_context.strip(),
        wrong_output=body.wrong_output.strip(),
        desired_output=(body.desired_output or "To be refined").strip(),
    )
    # DX.3: store error memory entry for admin
    store.add_error_memory(
        problem_signature=body.input_context[:200] if body.input_context else "—",
        mistake=body.wrong_output[:500] if body.wrong_output else "—",
        correction=body.desired_output[:500] if body.desired_output else "From feedback",
        learned=True,
    )
    # Optional: add a simple rule so next prompt reflects learning (demo visibility)
    derived = "Prefer more specific and realistic answers when the user asks for strategies or plans."
    rules.add_rule(derived)
    return {"added": True, "ts": ex.ts}


@app.get("/training-examples")
async def get_training_examples(limit: int = 100):
    """Return recent training examples (for admin or debugging)."""
    store = app.state.training_store
    return {"examples": store.get_examples(limit=min(limit, 500))}


# --- DX.3: Error memory for admin ---


@app.get("/learning/errors")
async def get_learning_errors(limit: int = 100):
    """Return error memory: problem_signature, mistake, correction, learned (DX.3)."""
    store = app.state.training_store
    return {"errors": store.get_error_memory(limit=min(limit, 500))}


@app.get("/evolution")
async def get_evolution():
    """Return rules + count for admin evolution panel (DX.2)."""
    rules = app.state.rules_store
    rule_list = rules.get_rules()
    return {"rules": rule_list, "rules_count": len(rule_list)}
