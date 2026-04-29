# Naming and Branding — EvolveChat

This document records **naming preferences**, **code-name options** for promotion, and **coordination with the JPO** on go-to-market. It is maintained by the Documentation Agent and aligned with the JPO.

---

## 1. Preferred Product Name: EvolveChat

**Decision (product owner preference):** The project and product are named **EvolveChat**. The name reflects **learning and evolution** from user feedback (prompt tuning, optional LoRA) without the pretension of the previous "God.AI" naming.

**Rationale:**
- **EvolveChat** is descriptive: a chat that evolves (improves) from feedback.
- Avoids religious/cultural sensitivity and overclaim.
- Suitable for public GitHub repo, docs, and UI.
- Aligns with demo narrative: "learns from error", "evolution panel".

**Where to apply:**
- **Product identity** (UI, API, identity table): use **EvolveChat** (or "Evolve Chat" in display copy where spacing reads better).
- **Documentation and internal references:** use "EvolveChat" for project and product.
- **Repository:** recommended repo name **evolve-chat** or **EvolveChat** for the public GitHub repository.

---

## 2. Code Name and Public Name (for promotion)

**Current:** **EvolveChat** is both the technical and public-facing name. No separate "code name" needed unless the team introduces a marketing alias later.

**Optional positioning line:** e.g. "EvolveChat — the chat that learns from your feedback."

**Personal twin / shadow (internal program name):** For narratives aimed at builders (e.g. "trains on how *you* work"), use language such as **personal cognitive twin**, **shadow context**, or **operator-local patterns** — always alongside **human control**, **no AGI claims**, and the public product name **EvolveChat**. Do not use theological or literal "life" framing in official product copy.

---

## 3. Repo and Technical References

- **Repository / folder name:** Recommended **evolve-chat** (kebab-case) or **EvolveChat** for the public GitHub repo. Local folder may match after clone/rename.
- **Identity table (DB):** The `name` field for the chatbot is **"EvolveChat"** (see default in memory-engine identity store and [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md)).
- **API and logs:** Use "EvolveChat" where the product is identified.

---

## 4. Coordination with JPO

- **Naming and branding** decisions (positioning, tagline, channels) are **coordinated with the JPO**.
- The Documentation Agent documents decisions and keeps this file and IDENTITY_VALUES_EMOTIONS in sync.

---

## 5. References

- [IDENTITY_VALUES_EMOTIONS.md](IDENTITY_VALUES_EMOTIONS.md) — Product identity (name, mission, tone).
- [ETHICS_AND_TRACEABILITY.md](ETHICS_AND_TRACEABILITY.md) — No AGI claims; product positioning.
- [TEAM_CONTEXT_FOR_COORDINATION.md](TEAM_CONTEXT_FOR_COORDINATION.md) — Team roles and coordination.
