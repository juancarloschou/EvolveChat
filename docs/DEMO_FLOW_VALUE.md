# EvolveChat — Demo Flow: Demonstrating Value (Learning from Error)

**Purpose:** Define the **exact demo flow** so any viewer sees that the system **learns from its errors**. Observable behaviour, not theory. Aligned with [ARCHITECTURE.md](ARCHITECTURE.md), [BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md), and current implementation (identity, values, prompt tuning, feedback).

**Audience:** JPO, Implementer, presenters. **Use with:** [DEMO_PATH.md](DEMO_PATH.md) (phased implementation), [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) (tasks). **Concrete messages to type in the chat:** [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md).

---

## 1. Objective and principle

- **Demo objective:** Show **real learning from human feedback** in 10–15 minutes.
- **Principle:** EvolveChat is **not** a single model or a plain chatbot; it is an **orchestrated cognitive system** (Orchestrator + Memory + Learning). The PMV must be **demonstrable quickly** and **honest** (no AGI claims; no real-time model retraining in the demo).

---

## 2. Four layers of the demo

### 2.1 What the user sees (UX)

| Step | User action | What they see |
|------|-------------|----------------|
| **1. First interaction (error)** | User asks a deliberately hard or ambiguous question (e.g. “Give me a marketing strategy for launching a travel app with no budget in Spain”). | Bot replies with a **mediocre or improvable** answer. |
| **2. Human feedback** | User clicks **👎** (and optionally adds a short reason: “Not realistic; it ignores organic social and partnerships”). | UI shows 👍/👎; feedback is sent. |
| **3. System acknowledges** | — | Bot (or UI) responds with an **acknowledgment**: e.g. “Thanks. I’ve registered that my answer was improvable. I will learn from this.” This is **not theatre**: it corresponds to the learning pipeline being triggered. |
| **4. Second interaction (improvement)** | User asks the **same or a similar** question again. | Bot replies with a **noticeably better** answer (e.g. includes organic channels, partnerships, realistic constraints). |
| **5. Admin / evolution panel** | Admin opens the evolution or errors panel. | They see: **Error detected** (e.g. “Unrealistic strategy”), **Rule or correction applied**, **Learning applied**. This is the “killer” proof. |

### 2.2 What happens in the backend (technical flow)

```
User message
    → API Gateway
    → Orchestrator
    → Memory (identity + last N turns) + Learning (prompt rules)
    → Build system prompt (identity + values + rules)
    → LLM Runtime
    → Response (optional post-filter)
    → Memory (append turn)
    → Response to user

User sends 👎
    → API Gateway (POST /feedback)
    → Orchestrator / Memory (store feedback)
    → Learning Engine (error classification, generate rule or training example)
    → Memory & prompt rules updated
    → Next chat request loads updated rules → improved behaviour
```

This matches the current architecture: [ARCHITECTURE.md](ARCHITECTURE.md) §4 (data flow), §4.1 (identity & values), §4.2 (prompt tuning).

### 2.3 What happens in the “brain” (cognitive layer)

- **Error detection:** Feedback (👎) triggers the learning pipeline. Optionally, the learning engine records an **error signature** (e.g. domain, trigger, type).
- **Belief / rule update:** A new **prompt rule** (or training example) is stored (e.g. “Prefer realistic strategies; include organic channels and partnerships”). The orchestrator loads these rules on the next request (GET /rules) and injects them into the system prompt.
- **Memory of the error:** Optionally stored (e.g. problem_signature, mistake, correction, learned) for admin visibility and persistence.
- **Immediate application:** For the PMV, **learning is applied via prompt rules** (dynamic prompt). LoRA training is **offline** (later), not in the live demo.

See [BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md) (learning, evolution, memory).

### 2.4 How we prove it is not just prompt engineering

| Proof | What to do |
|-------|------------|
| **Persistence** | Reload the page or start a **new session**. Ask the **same** question again. The answer remains **improved** (rules are stored and loaded every time). |
| **Generalization** | Ask a **different** question with the **same** pattern (e.g. “Growth plan for a SaaS with no budget”). The bot applies the **same** learned principles. |
| **Internal register** | In admin: show **errors**, **rules added from feedback**, and optionally “applied to N answers” or “learning applied”. |

---

## 3. What the demo does **not** do (important)

- Does **not** retrain the model in real time.
- Does **not** modify base weights during the demo.
- Does **not** claim AGI or consciousness.
- **Does** claim: **structured, cumulative learning** from human feedback (rules + optional LoRA later). This is honest and credible.

---

## 4. Demo script (for presenters)

1. “I’m going to make it fail.” (Ask a tough question.)
2. “I tell it it was wrong.” (Click 👎, optional comment.)
3. “It acknowledges the error.” (Acknowledgment message.)
4. “It learns.” (Rule stored; next prompt includes it.)
5. “It doesn’t forget.” (New session, same question → still improved.)
6. “It applies what it learned to other cases.” (Different question, same principle.)

This script sells the demo. **Exact messages to type in the chat** (copy-paste): see [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md).

---

## 5. Signals that the demo works

- The bot (or UI) **verbalizes learning** (acknowledgment after 👎).
- The **improvement is visible** (second answer is better).
- **Memory persists** (rules and optionally error memory).
- The **admin panel shows evolution** (errors, rules, learning applied).
- **Behaviour changes** in a way that is attributable to feedback.

---

**Demo viability:** For the “ask again → better answer” moment to work, the system must have at least one rule derived from feedback (or added manually). Ensure either **LE2.1** is implemented (automatic rule from 👎) or rules are added manually (e.g. via POST /rules or admin) before or during the demo; otherwise the evolution panel (DX.2) has nothing to show.

---

## 6. Implementation alignment (current vs demo value)

| Demo need | Current implementation | Gap (backlog) |
|-----------|------------------------|----------------|
| User sends 👎 | ✅ POST /feedback, stored | — |
| Learning triggered | ✅ Feedback → Learning Engine (LE2.1, LE2.2); rules stored | — |
| Next answer improved | ✅ Orchestrator loads rules (O2.3), injects in prompt | — |
| Acknowledgment message | ⚠️ Not yet explicit | **DX.1** — Show acknowledgment after 👎 (frontend or orchestrator) |
| Admin sees errors | ✅ GET /admin/errors (G2.3, F2.2) | — |
| Admin sees “learning applied” / evolution | ⚠️ Only errors list | **DX.2** — Evolution panel: rules from feedback, or “learning applied” |
| Error memory (signature, correction) | ⚠️ Optional | **DX.3** — Learning engine store/expose error signature for admin |
| Belief store (confidence before/after) | 🔮 Post-PMV | Optional; see ARCHITECTURE “Post-PMV vision” |

Tasks **DX.1**, **DX.2**, **DX.3** are defined in [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) § “Demo value (demonstrar aprendizaje)”.

---

## 7. References

- [DEMO_SCRIPT_MESSAGES.md](DEMO_SCRIPT_MESSAGES.md) — **Concrete messages to type** at http://localhost:3000 to show learning, acknowledgment, and evolution.
- [ARCHITECTURE.md](ARCHITECTURE.md) — System view, data flow, cognitive core.
- [BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md) — Memory, learning, evolution.
- [DEMO_PATH.md](DEMO_PATH.md) — Phased implementation steps.
- [BACKLOG_DEMO_2_WEEKS.md](BACKLOG_DEMO_2_WEEKS.md) — Task list including demo-value tasks.
- [ARCHITECT_DESIGN_REVIEW_AND_RISKS.md](ARCHITECT_DESIGN_REVIEW_AND_RISKS.md) §6.1 — Risk mitigation status; demo script and LLM behaviour.
