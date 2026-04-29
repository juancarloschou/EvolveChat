# Local model matrix — under 10B parameters (LM3.2)

**Purpose:** Choose a **primary**, **secondary**, and **fallback** open model for EvolveChat and Twin IA demos on **8 GB VRAM** (e.g. RTX 4060) and on **CPU / large RAM** (e.g. 64 GB system RAM, no discrete GPU or shared VRAM).

**Constraint:** Models listed here are **roughly under 10B parameters** in common Ollama tags. VRAM figures are **indicative** for Q4_K_M–style quantizations; always verify with `ollama show <model>` and a short `ollama run` on your host.

| Role | Model (Ollama tag example) | Approx size | 8 GB VRAM | 64 GB RAM (CPU) | Notes |
|------|----------------------------|-------------|-----------|-----------------|-------|
| **Primary** | `llama3.2` (3B) or `llama3.2:1b` | 1–3B | Comfortable | Fast | Strong instruction following for demos; prefer 3B on GPU. |
| **Secondary** | `mistral` (7B) or `qwen2.5-coder:7b` | ~7B | Tight Q4; may swap | Slow but viable | Better reasoning/coding; watch VRAM with context length. |
| **Fallback** | `phi3:mini` or `gemma2:2b` | 2–4B | Safe | OK | When 7B does not fit VRAM or CPU run must stay responsive. |

**Recommendations**

- **Default demo stack:** `llama3.2` on GPU (documented in deployment README) — good balance of quality and speed on 8 GB.
- **Coding-heavy Twin sessions:** try `qwen2.5-coder:7b` as secondary; if OOM, fall back to `llama3.2` or `phi3:mini`.
- **Ethics / branding:** Do not imply “full cognitive clone” in UI; procedural hints are **operator-controlled patterns** (see [NAMING_AND_BRANDING.md](../../docs/NAMING_AND_BRANDING.md), [ETHICS_AND_TRACEABILITY.md](../../docs/ETHICS_AND_TRACEABILITY.md)).

**Next:** Run the benchmark gate in [OLLAMA_BENCHMARK_GATE.md](../../deployment/docs/OLLAMA_BENCHMARK_GATE.md) (LM3.3) and record results next to this table in your environment report.
