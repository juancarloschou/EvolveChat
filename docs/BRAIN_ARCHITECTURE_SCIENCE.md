# EvolveChat — Brain Architecture: Science of Mind and Behaviour

This document grounds the **cognitive core** of EvolveChat in brain science and psychology. It refines the internal “brain” of the system (Orchestrator + Memory + Learning) using concepts from **neuroscience**, **cognitive psychology**, and **computational cognitive science**, so the architecture can be mastered, extended, and kept consistent with evidence-based models of cognition, identity, memory, learning, and behaviour.

**You can master the brain of EvolveChat by using:**
- **[ARCHITECTURE.md](ARCHITECTURE.md)** — system and data flow.
- **[BRAIN_ARCHITECTURE_SCIENCE.md](BRAIN_ARCHITECTURE_SCIENCE.md)** (this doc) — scientific mapping, refined layers, and glossary.
- **[IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md)** and **[MEMORY_MODEL.md](MEMORY_MODEL.md)** — implementation details aligned with that mapping.

**Audience:** Architect, JPO, Implementer.

---

## 1. Scientific Pillars (Summary)

| Domain | Science | EvolveChat mapping |
|--------|---------|----------------|
| **Cognition** | Thalamocortical processing; sensation → representation → action | Perception layer → Belief system → Memory → Learning → Update |
| **Memory** | Episodic, semantic, personal semantic; self-memory system | Episodic (turns), Semantic (beliefs), Identity (self-model), Vector (similarity) |
| **Identity / self** | Narrative self from memory; medial PFC self-referential processing | Stored identity + values; injected into every “thought” (prompt) |
| **Conscience / values** | vmPFC: emotion regulation + moral judgment; values as constraints | Fixed value rules in prompt; post-filter; no reinforcement of harmful feedback |
| **Learning** | Plasticity; reward prediction error; learning from error | Learning Engine: error classification, training examples, prompt rules, optional LoRA |
| **Evolution** | Adaptive systems; versioned identity and rules | evolution_version, prompt rules, LoRA adapters, rollback |
| **Behaviour** | Executive function + metacognition; strategy selection, self-monitoring | Metacognition layer; strategy switch; risk assessment; self-monitor |

---

## 2. Cognition and Brain Architecture

**Science:** Cognition is supported by **thalamocortical** systems: sensory and internal signals are transformed into representations, which feed memory, reasoning, and action. Consciousness research emphasises integrated processing across cortical areas rather than a single “centre.”

**EvolveChat refinement:** The internal cognitive core is a **pipeline of layers** (perception → belief → memory → learning → update → metacognition), not a single black box. Each layer has a clear role and interface, analogous to functional brain circuits:

- **Perception layer:** Error detection, intent, sentiment, confidence (sensory and feedback “input”).
- **Belief system:** Coherent world and self model; contradiction resolution (belief store, confidence).
- **Memory system:** Episodic, semantic, identity, vector — see §3.
- **Learning engine:** Error-to-pattern; updates to rules and (optionally) model.
- **Metacognition:** Self-monitor, strategy switch, risk assessment (“thinking about thinking”).

This keeps the architecture **explainable** and **evolvable**: we can tune or replace one layer using the same scientific vocabulary.

---

## 3. Memory: Episodic, Semantic, Identity, Vector

**Science:** Human self-knowledge rests on **episodic memory** (contextual, autobiographical events) and **semantic memory** (general facts). **Personal semantic memory** (facts about oneself) sits between them and supports the narrative self. The **medial prefrontal cortex** and related regions integrate these into a sense of identity. Memory is central to “who we are.”

**EvolveChat mapping:**

| Brain concept | Memory type | EvolveChat implementation |
|---------------|-------------|----------------------|
| Episodic | Contextual events, “what happened in this conversation” | MongoDB: turns per session_id; last N turns for context |
| Semantic | General knowledge, beliefs | PostgreSQL (or similar): beliefs, propositions, confidence |
| Personal semantic / identity | “Who I am”: mission, tone, traits, version | Identity table: name, mission, tone, personality_traits, evolution_version |
| Similarity-based retrieval | Associative recall (e.g. “like that other situation”) | Vector store (Qdrant/FAISS): embeddings, RAG |

**Refinement:** Treat **identity** as the system’s **persistent self-model**, read at request time and injected into every prompt (like self-referential processing). Episodic memory provides the **current narrative context**; semantic and vector stores support **grounding and retrieval**. This aligns with [MEMORY_MODEL.md](MEMORY_MODEL.md) and [ARCHITECTURE.md](ARCHITECTURE.md) §4.1.

---

## 4. Identity and the Narrative Self

**Science:** The brain builds a **narrative sense of self** by integrating body, history, present, and world. Identity is not a fixed tag but a **construct maintained over time** via memory and self-referential processing.

**EvolveChat refinement:**

- **Identity** = stored self-model (name, mission, tone, personality_traits, evolution_version) in SQL; read by Orchestrator on every request.
- **Narrative continuity** = same session_id → same episodic context (last N turns) so “the same self” is talking with history.
- **Evolution** = evolution_version and prompt rules / LoRA allow the “self” to adapt over time without losing the core (values remain fixed).

No claim to consciousness or “soul”; the architecture only implements a **consistent, evolvable self-model** and narrative continuity, informed by how the brain uses memory for identity.

---

## 5. Conscience, Values, and Moral Behaviour

**Science:** **Moral judgment** involves both **emotion and cognition**; the **ventromedial prefrontal cortex (vmPFC)** is key for emotion regulation and value-based decisions. Values act as **constraints** that modulate behaviour; damage to prefrontal regions can shift moral choices (e.g. more utilitarian, less emotionally regulated).

**EvolveChat refinement:**

- **Fixed value rules** (do not harm, do not manipulate, do not deceive, respect autonomy, prioritise wellbeing) = **non-negotiable constraints** in the “moral” layer, analogous to vmPFC-mediated regulation.
- **Implementation:** (1) Rules in **system prompt** so every response is conditioned on values; (2) **Post-filter** (blocklist/regex) as a safety net on output; (3) **Learning**: do not reinforce harmful feedback (no “reward” for violating values).
- **Emotions (functional):** Internal states (confidence, doubt, curiosity, concern) that **modulate tone and caution** (e.g. more hedging when doubtful). Implemented as in [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md).

This keeps “conscience” in the architecture as **value-based regulation of behaviour**, not as a claim about subjective experience.

---

## 6. Learning and Evolution

**Science:** Learning involves **plasticity** and often **reward prediction error** (updating from outcomes). Evolution of behaviour can be seen as **adaptation over time** (e.g. neural networks with plastic connections and neuromodulation). Human-like learning benefits from **causal models**, **compositionality**, and **learning-to-learn**.

**EvolveChat refinement:**

- **Learning Engine:** Receives feedback (e.g. negative); classifies errors; generates training examples (input, wrong, desired); stores **prompt rules**; optionally runs LoRA training.
- **Orchestrator:** Loads **prompt rules** (e.g. from Learning Engine) and appends them to the system prompt (O2.3); uses identity and values every time.
- **Evolution:** Tracked via evolution_version (identity) and versioned prompt rules / LoRA adapters; **rollback** preserves the ability to revert.

So **learning** = updating rules and (optionally) model from feedback; **evolution** = versioned, reversible change of the self-model and behaviour.

---

## 7. Metacognition and Executive Function

**Science:** **Executive function** monitors and controls action and attention; **metacognition** (“thinking about thinking”) monitors and controls those executive processes at a higher tier. Both support **self-regulation**, strategy selection, and adaptation to new tasks.

**EvolveChat refinement:**

- **Metacognition** in the cognitive core = explicit layer that can: **self-monitor** (e.g. confidence, failure modes), **switch strategy** (e.g. when to ask for clarification, when to be concise), **assess risk** (e.g. ethical flags → suggest human review).
- Implemented via: confidence/uncertainty in the perception layer; functional emotions (doubt, concern) affecting prompt and style; optional “metacognitive” rules in the prompt (e.g. “if uncertain, say so”).

This gives the system a **second-order** layer that can adjust how it uses the rest of the pipeline, without requiring a separate “soul” or consciousness—only structured self-regulation.

---

## 8. Refined Internal Architecture (Cognitive Core)

The following refines [ARCHITECTURE.md](ARCHITECTURE.md) §2 using the science above. Same components, clearer roles and names:

```
[Perception]           → Error detection, intent, sentiment, confidence
        ↓
[Belief System]        → Belief store, confidence, contradiction resolution
        ↓
[Memory System]        → Episodic (turns) | Semantic (beliefs) | Identity (self-model) | Vector (RAG)
        ↓
[Learning Engine]      → Error classification, training examples, prompt rules, optional LoRA
        ↓
[Hypothesis Generator] → Alternatives, ranking (e.g. prompt candidates)
        ↓
[Simulation / Safety]  → Sandbox, safety validation, post-filter
        ↓
[Update Engine]        → Prompt tuning, LoRA, rollback (versioned evolution)
        ↓
[Metacognition]        → Self-monitor, strategy switch, risk assessment
```

**Data flow (identity and behaviour):** Every request loads **identity** (self-model) and **values** (conscience constraints); uses **episodic** context (last N turns); optionally **semantic/vector** for grounding; **Learning** updates rules and (optionally) model from feedback; **Metacognition** can modulate strategy and caution.

---

## 9. Glossary (Science → EvolveChat)

| Term | In brain/psychology | In EvolveChat |
|------|---------------------|----------|
| **Cognition** | Processing from sensation to thought and action | Pipeline: Perception → Belief → Memory → Learning → Update → Metacognition |
| **Episodic memory** | Contextual autobiographical events | Conversation turns per session (MongoDB) |
| **Semantic memory** | General knowledge and facts | Belief store, propositions (SQL) |
| **Identity / self** | Narrative self from memory; self-referential processing | Identity table; injected into every prompt |
| **Conscience / values** | vmPFC; moral judgment; emotion regulation | Fixed value rules + post-filter + no reinforcement of harm |
| **Learning** | Plasticity; reward prediction error | Learning Engine: errors → rules / LoRA |
| **Evolution** | Adaptive, versioned change | evolution_version; prompt rules; LoRA; rollback |
| **Metacognition** | Thinking about thinking; self-regulation | Layer for self-monitor, strategy switch, risk assessment |
| **Behaviour** | Observable actions under executive and metacognitive control | Model output after identity, values, context, and post-filter |

---

## 10. References (conceptual)

- Brain basis of cognition; thalamocortical systems; neural correlates of consciousness (Nature, Cell, neuroscience reviews).
- Episodic vs semantic vs personal semantic memory; self-memory system; medial PFC (NCBI, eLife, The Conversation).
- Executive function and metacognition; Common Model of Cognition + metacognition (Frontiers, arXiv, ScienceDirect).
- Ventromedial PFC; emotion regulation and moral judgment (NCBI, Springer).
- Learning and evolution in cognitive systems; building machines that learn like people (Nature, arXiv, cognitive science proceedings).

For implementation details, see [ARCHITECTURE.md](ARCHITECTURE.md), [MEMORY_MODEL.md](MEMORY_MODEL.md), [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md), and [LEARNING_AND_LORA.md](LEARNING_AND_LORA.md).
