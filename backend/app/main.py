from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import select
from .config import settings
from .db import Base, engine, get_db, SolveRecord
from .schemas import SolveRequest, SolveResponse, HealthResponse
from .engines.math_engine import solve_math, MathProblemError
from .engines.llm_engine import ask_llm

Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="0.1.0", description="Modular AI problem-solving platform API")
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in settings.cors_origins.split(",")], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/api/health", response_model=HealthResponse)
def health():
    return {"status": "ok", "app": settings.app_name}

@app.post("/api/solve", response_model=SolveResponse)
async def solve(request: SolveRequest, db: Session = Depends(get_db)):
    domain = request.domain
    if domain == "auto":
        domain = "math" if any(ch.isdigit() for ch in request.problem) and any(op in request.problem for op in "+-*/=^()") else "general"
    try:
        if domain == "math":
            answer, steps, verified = solve_math(request.problem)
            used_engine = "sympy"
        else:
            answer = await ask_llm(request.problem, domain)
            steps = ["Classified the request.", "Requested a structured solution from the configured language model.", "Review the assumptions and independently verify high-impact results."]
            verified = False
            used_engine = "llm"
    except MathProblemError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Solver provider error: {type(exc).__name__}") from exc
    record = SolveRecord(problem=request.problem, domain=domain, answer=answer, engine=used_engine)
    db.add(record); db.commit(); db.refresh(record)
    return SolveResponse(id=record.id, domain=domain, answer=answer, steps=steps, engine=used_engine, verified=verified,
                         note=None if verified else "AI-generated response; verify important claims independently.")

@app.get("/api/history")
def history(limit: int = 20, db: Session = Depends(get_db)):
    limit = max(1, min(limit, 100))
    rows = db.scalars(select(SolveRecord).order_by(SolveRecord.id.desc()).limit(limit)).all()
    return [{"id": r.id, "problem": r.problem, "domain": r.domain, "answer": r.answer, "engine": r.engine, "created_at": r.created_at.isoformat()} for r in rows]
