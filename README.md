# Universal AI Problem Solver — Project 001

A modular full-stack starter with a Next.js dashboard, FastAPI backend, SymPy math engine, optional OpenAI-compatible LLM provider, and SQLite solve history.

## Requirements
- Python 3.12+
- Node.js 20+
- npm

## Run locally

### 1. Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```
The API docs are at http://localhost:8000/docs. Math solving works without an LLM key.

### 2. Frontend (new terminal)
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:3000.

### 3. Configure an AI provider
Edit `backend/.env` and set `LLM_BASE_URL`, `LLM_API_KEY`, and `LLM_MODEL` to an OpenAI-compatible chat-completions provider. For Ollama, start Ollama and use its OpenAI-compatible endpoint, e.g. `http://localhost:11434/v1`, with the installed model name. Do not commit `.env` or API keys.

## API
- `GET /api/health`
- `POST /api/solve` body: `{"problem":"2 + 2","domain":"math"}`
- `GET /api/history?limit=20`

## Tests
```bash
cd backend
pytest
```

## Important limitations
This is a runnable v0.1 foundation, not a finished universal solver or Google-scale production system. Non-math domains require an LLM provider. The math parser is intentionally limited and should be hardened before exposure to untrusted public traffic. There is no authentication, tenant isolation, distributed queue, web research, file upload, or production code-execution sandbox yet. Never execute user-generated code directly on the API server. Add a separately isolated sandbox before enabling code execution.
# universal-ai-problem-solver
# universal-ai-problem-solver
# universal-ai-problem-solver
# universal-ai-problem-solver
