# AgentPPT

Agentic application scaffold for ingesting multi-modal sources, synthesizing themes/clusters, and generating executive-ready PowerPoint decks with citation-first guardrails.

## Deliverables in this scaffold
- PRD: `docs/01-prd.md`
- Architecture diagram: `docs/02-architecture.md`
- REST API list: `docs/03-api.md`
- Data schemas: `docs/04-data-schemas.json`
- Agent contracts: `docs/05-agent-contracts.md`
- Backend API: `backend/app/main.py`
- PPT generator: `backend/app/services/ppt_generator.py`
- Worker scaffold: `workers/worker.py`
- Frontend scaffold: `frontend/`
- Test plan + smoke tests: `backend/tests/test_api.py`, `docs/06-test-plan.md`

## Run backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=. uvicorn app.main:app --reload
```

## Run frontend
```bash
cd frontend
npm install
npm run dev
```

## Run tests
```bash
cd backend
source .venv/bin/activate
PYTHONPATH=. pytest -q
```
