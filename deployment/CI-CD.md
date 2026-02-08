# CI/CD — EvolveChat

Pipeline design for build, test, and deploy.

## Goals

- Build and test every module on PR/push.
- Produce container images per module (when applicable).
- Optional: deploy to staging/production (e.g. Azure or K8s).

## Suggested pipeline (e.g. GitHub Actions)

1. **Checkout** monorepo.
2. **Matrix or parallel jobs:**
   - **frontend:** `npm ci`, `npm run build`, `npm test`
   - **api-gateway:** `dotnet restore`, `dotnet build`, `dotnet test`
   - **orchestrator:** `pip install -r requirements.txt`, `pytest`
   - **llm-runtime:** Optional (no GPU in CI); lint/unit only or skip
   - **memory-engine:** Build if it is a service; run migrations or schema check
   - **learning-engine:** `pip install -r requirements.txt`, `pytest`
3. **Docker:** Build images for each module (optional; e.g. on main branch).
4. **Integration (optional):** Start Compose with mock or real dependencies; run API tests against gateway.

## Branch policy

- **main** protected; require PR and passing CI.
- Feature branches per Epic/Story; merge after review.

## Deployment (optional)

- **Staging:** On merge to `main`, build images and deploy to staging (e.g. Azure App Service or K8s).
- **Production:** Manual approval or tag-based release; same images as staging, different config.

## Implemented workflow (D2.1)

**File:** `.github/workflows/build-and-test.yml`

- **Trigger:** push and pull_request to `main` / `master`.
- **Steps:** Checkout → Frontend (npm ci, npm test) → API Gateway (dotnet test) → Orchestrator (venv, pytest) → Memory-engine (venv, pytest) → Learning-engine (venv, pytest).
- **Reference:** [RUN_TESTS_FOR_QA.md](../docs/RUN_TESTS_FOR_QA.md) for per-module commands.
- **Integration tests (IT1.x, IT2.x):** Require full stack (`docker-compose up`); run locally or in a separate job with Docker when needed.
