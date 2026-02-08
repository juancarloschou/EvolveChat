# Local setup — Python virtual environments

**Why:** Avoid installing packages (e.g. `pytest`, `fastapi`) in the **global** Python. Each project or module can have its own `venv` with the exact versions from `requirements.txt`.

**Recommended:** One virtual environment **per Python module** (orchestrator, memory-engine, learning-engine, deployment/tests) so dependencies do not clash.

---

## Step 1 — Create a virtual environment (per module)

Open PowerShell and go to the repo root, then to the module folder. Example for **orchestrator**:

```powershell
cd C:\Development\IA\EvolveChat\orchestrator
python -m venv .venv
```

This creates a folder `.venv` inside `orchestrator` (Python, pip, and a clean site-packages live there).

Repeat for each Python module where you will run tests or the app:

```powershell
cd C:\Development\IA\EvolveChat\memory-engine
python -m venv .venv

cd C:\Development\IA\EvolveChat\learning-engine
python -m venv .venv

cd C:\Development\IA\EvolveChat\deployment\tests
python -m venv .venv
```

You only need to create each `.venv` once (unless you delete it).

---

## Step 2 — Activate the virtual environment

**Windows (PowerShell):**

```powershell
# Example: orchestrator
cd C:\Development\IA\EvolveChat\orchestrator
.\.venv\Scripts\Activate.ps1
```

You should see `(.venv)` (or the folder name) at the start of the prompt. All `pip` and `python` commands now use that environment.

**Windows (CMD):**

```cmd
cd C:\Development\IA\EvolveChat\orchestrator
.venv\Scripts\activate.bat
```

**Deactivate when done:** run `deactivate`.

---

## Step 3 — Install dependencies inside the venv

With the venv **activated** for that module:

```powershell
# You are in orchestrator and (.venv) is active
pip install -r requirements.txt
```

Then run tests:

```powershell
python -m pytest tests/ -v --tb=short
```

Repeat for each module: **activate** its `.venv` → `pip install -r requirements.txt` → run pytest (or the app).

---

## Quick reference — one module from scratch

Example: **orchestrator** (first time + run tests).

```powershell
cd C:\Development\IA\EvolveChat\orchestrator
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest tests/ -v --tb=short
deactivate
```

---

## Optional — single venv for all Python modules (shortcut)

If you prefer **one** venv for the whole repo (simpler, but dependency versions must be compatible across modules):

```powershell
cd C:\Development\IA\EvolveChat
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r orchestrator/requirements.txt
pip install -r memory-engine/requirements.txt
pip install -r learning-engine/requirements.txt
pip install -r deployment/tests/requirements.txt
```

Then from repo root (with this venv active) you can run:

```powershell
python -m pytest orchestrator/tests/ -v --tb=short
python -m pytest memory-engine/tests/ -v --tb=short
python -m pytest learning-engine/tests/ -v --tb=short
```

**Recommendation:** Prefer **per-module venv** (Step 1–3) to avoid version conflicts; use the single-venv shortcut only if you are sure all requirements are compatible.

---

## If PowerShell blocks Activate.ps1

If you see an execution policy error:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then run `.\.venv\Scripts\Activate.ps1` again.

---

## .gitignore

The repo should ignore `.venv` (and `venv/`) so the environment is not committed. If not already there, add to `.gitignore`:

```
.venv/
venv/
```

---

## See also

- [GETTING_STARTED.md](GETTING_STARTED.md) — Full local setup (Node, .NET, Docker, run order).
- [RUN_TESTS_FOR_QA.md](RUN_TESTS_FOR_QA.md) — Commands to run tests for QA (uses venv per module).
