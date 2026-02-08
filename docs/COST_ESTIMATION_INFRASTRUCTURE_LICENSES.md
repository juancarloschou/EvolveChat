# EvolveChat — Cost Estimation: Infrastructure & Licenses

Estimate based on the **current technical plan** (ARCHITECTURE, GETTING_STARTED, deployment, BACKLOG). Focus: **free or very low cost**; constraints: **mid-range Linux server** + **Azure $50/month credit**.

---

## 1. Stack Summary (from docs)

| Component        | Technology (from docs)     | Role                          |
|-----------------|----------------------------|-------------------------------|
| Frontend        | React                      | Static SPA or served          |
| API Gateway     | ASP.NET Core (.NET 8)      | Reverse proxy, auth           |
| Orchestrator    | Python FastAPI             | Prompt, memory, LLM call      |
| LLM Runtime     | Ollama / vLLM (proxy)      | Inference (local or cloud)    |
| Episodic memory | MongoDB                    | Conversations, feedback       |
| Identity / SQL  | PostgreSQL                 | Identity, optional metadata   |
| Vector store    | Qdrant / FAISS (optional)  | RAG, semantic search          |
| Learning Engine | Python, PyTorch, PEFT      | Prompt tuning, LoRA           |
| Deployment      | Docker, Compose, optional K8s/Azure | Run and optional cloud deploy |

---

## 2. Licenses (per component)

| Component        | License / cost        | Notes |
|-----------------|------------------------|--------|
| React           | MIT (free)             | No cost. |
| .NET 8          | Free (Microsoft)      | Cross-platform; no license fee. |
| Python / FastAPI| Open source (free)     | No cost. |
| Ollama          | Free (MIT)             | Self-hosted inference. |
| vLLM            | Open source (free)     | Self-hosted. |
| MongoDB         | Community: free       | Self-hosted. Atlas: free tier 512 MB. |
| PostgreSQL      | PostgreSQL License (free) | No cost. |
| Qdrant          | Apache 2.0 (free)      | Self-hosted or Qdrant Cloud (paid above free tier). |
| FAISS           | MIT (free)             | Library; no service cost. |
| PyTorch / PEFT  | BSD (free)             | No cost. |
| Docker          | Free for dev/small use | Docker Desktop may have limits; Docker Engine on Linux free. |
| **Total licenses** | **€0** (all free if self-hosted / free tiers) | No mandatory paid software in the current plan. |

**Conclusion:** The documented stack is **100% free from a license perspective** if you use community/OSS and self-host.

---

## 3. Infrastructure Cost Estimation

### 3.1 What the plan needs (from GETTING_STARTED, ARCHITECTURE)

- **Compute:** 1 machine to run all services (or split: app server + DB server). Optional **GPU** (8 GB VRAM) for LoRA and comfortable inference.
- **Memory:** ~2–4 GB RAM for app stack (gateway, orchestrator, memory-engine, learning-engine, frontend); more if LLM runs on same box (e.g. +8–16 GB for 7B model with Ollama).
- **Storage:** Moderate (DBs + models + adapters). Example: 5–20 GB for DBs, 4–10 GB per LLM model, plus logs.
- **Network:** Outbound for frontend users; optional outbound to cloud LLM if you add Azure OpenAI later.

### 3.2 Scenario A — All on your Linux server (€0 infra)

| Resource        | Assumption              | Cost   |
|-----------------|-------------------------|--------|
| Compute         | Your mid-range Linux    | €0     |
| MongoDB         | Self-hosted on same box| €0     |
| PostgreSQL      | Self-hosted on same box| €0     |
| Ollama + model  | On same server (CPU or GPU) | €0 |
| Docker/Compose  | All services on server | €0     |
| **Total**       |                         | **€0/month** |

**Idea to keep it free:** Run the **entire stack on your Linux server**: Docker Compose with gateway, orchestrator, memory-engine, llm-runtime (Ollama proxy), frontend; MongoDB + PostgreSQL in Compose or native. No Azure usage. Optional: run Ollama on the host and point llm-runtime to it (as in deployment README) to avoid GPU in Docker if that’s simpler.

**Limits:** Depends on server CPU/RAM; if no GPU, use a small quantized model (e.g. 7B) on CPU or defer LoRA to a machine with GPU.

---

### 3.3 Scenario B — Linux server + Azure ($50/month)

Use Azure only where it really helps; keep the rest on your server to stay within **$50/month**.

| Use of Azure              | Approx. cost (USD/mo) | Notes |
|----------------------------|------------------------|--------|
| **Option B1 — DBs in Azure** | | |
| Azure Database for MongoDB (basic) or Cosmos DB free tier | 0–25 | Cosmos free tier: 1 KB/s + 1 K RU/s; or run MongoDB on a small VM. |
| Azure Database for PostgreSQL (flexible, B1ms) | ~15–25 | Small instance; or use your server. |
| **Option B2 — Compute for LLM / LoRA** | | |
| Azure VM (e.g. NCasT4_v3, 1 GPU, 4 vCPU, 28 GB RAM) | ~200+ | Exceeds $50; not recommended for “very cheap”. |
| Azure VM (B2s, 2 vCPU, 4 GB) — no GPU, app only | ~15–20 | For gateway/orchestrator/memory only; LLM on your server. |
| **Option B3 — Containers / PaaS** | | |
| Azure Container Apps (consumption) | 0–20 | Free tier: 180,000 vCPU-s + 360,000 GiB-s; good for API/orchestrator. |
| App Service (B1) per app         | ~13 each | Can add up; prefer Container Apps or VM. |
| **Option B4 — Storage / misc** | | |
| Blob storage (LRS, hot)          | &lt; 5   | For backups, model cache, artifacts. |
| **Recommended use of $50**      | | |
| Container Apps (or 1 small VM) + Blob + optional managed DB | 0–50 | Stay within credit. |

**Ideas to stay free or very cheap on Azure:**

1. **Use Azure free tier / credits only:**  
   - Container Apps free tier for API Gateway + Orchestrator (or small VM B1ms if you prefer).  
   - Blob storage for backups (first 5 GB LRS free in some accounts).  
   - Avoid paid MongoDB/PostgreSQL if your server can run them (keep DBs on Linux server).

2. **Keep heavy work on your server:**  
   - Run **Ollama + MongoDB + PostgreSQL + (optional) Qdrant** on your Linux server.  
   - Use Azure for: public-facing gateway/orchestrator (and optionally frontend), backups, or CI/CD (Azure DevOps / GitHub Actions).

3. **Hybrid (within $50):**  
   - **Linux server:** MongoDB, PostgreSQL, Ollama, optional Qdrant, learning-engine when it runs.  
   - **Azure:** 1× small VM (B1ms) or Container Apps for api-gateway + orchestrator + static frontend; Blob for backups.  
   - Estimate: ~$15–25 (VM or Container Apps) + $0–5 (storage) ≈ **$20–30/month**, leaving margin in the $50.

---

### 3.4 Scenario C — “Demo only” (minimal Azure)

| Item              | Where        | Cost   |
|-------------------|-------------|--------|
| Full stack        | Your Linux  | €0     |
| Azure             | Optional: Blob backup, or CI (Azure DevOps free tier) | €0 (within free tier) |
| **Total**         |             | **€0** |

**Idea:** Do not use Azure for runtime at all; use it only for backups or pipelines within free tier. All runtime cost = **€0**.

---

## 4. Summary Table (monthly)

| Scenario | Where runs what | Est. cost (EUR/USD) | Best for |
|----------|-----------------|----------------------|----------|
| **A — All on your server** | Everything on Linux (Docker + Ollama + MongoDB + Postgres) | **€0** | Demo, dev, low traffic; free. |
| **B — Hybrid (within $50)** | DBs + Ollama on server; gateway/orchestrator (and optional frontend) on Azure (Container Apps or small VM) | **~$20–35** (within $50) | Public URL, some scaling, still cheap. |
| **C — Demo, Azure only free tier** | Stack on server; Azure for backup/CI only | **€0** | Same as A with optional cloud backup/CI. |

---

## 5. Recommendations (free or very economic)

1. **Default: run everything on your Linux server**  
   - Docker Compose as in deployment README; MongoDB + PostgreSQL in Compose; Ollama on host or in container.  
   - **Cost: €0.** Fits the current technical plan and GETTING_STARTED.

2. **If you want a public endpoint or redundancy**  
   - Keep DBs and Ollama on the server.  
   - Put only **api-gateway + orchestrator (+ static frontend)** on Azure (Container Apps free tier or one B1ms VM).  
   - Stay under **$50/month** easily (often $0–25 if you use free tiers).

3. **Licenses**  
   - Do **not** introduce paid products: the plan works with React, .NET, Python, Ollama, MongoDB Community, PostgreSQL, Qdrant/FAISS, Docker — all free.

4. **Optional Azure usage within $50**  
   - Prefer **Container Apps** (consumption) or one **B1ms** VM.  
   - Use **Blob** for backups/artifacts.  
   - Avoid managed MongoDB/PostgreSQL unless you specifically want them; self-hosting on your server is cheaper.

5. **GPU / LoRA**  
   - If your server has no GPU: use CPU for small models (slower) or run LoRA/inference less often.  
   - Adding GPU in Azure is expensive; for “very economic”, keep GPU on your own hardware or skip LoRA in production initially.

---

## 6. References

- [ARCHITECTURE.md](ARCHITECTURE.md) — Components and tech.
- [GETTING_STARTED.md](GETTING_STARTED.md) — Prerequisites, GPU, run order.
- [deployment/README.md](../deployment/README.md) — Compose, env, Ollama.
- [deployment/env.example](../deployment/env.example) — Config and URLs.
- [DEPENDENCIES_MATRIX.md](DEPENDENCIES_MATRIX.md) — Build and run order.

---

*Document owner: JPO. Update when the technical plan or deployment options change.*
