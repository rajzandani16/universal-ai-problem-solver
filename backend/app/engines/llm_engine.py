import httpx
from ..config import settings

async def ask_llm(problem: str, domain: str) -> str:
    if not settings.llm_base_url or not settings.llm_api_key:
        raise RuntimeError("LLM is not configured. Set LLM_BASE_URL and LLM_API_KEY in backend/.env.")
    url = settings.llm_base_url.rstrip("/") + "/chat/completions"
    headers = {"Authorization": f"Bearer {settings.llm_api_key}"}
    payload = {
        "model": settings.llm_model,
        "messages": [
            {"role": "system", "content": "You are a careful problem-solving assistant. Explain assumptions, show concise steps, distinguish verified facts from estimates, and never claim to have executed code or checked sources unless you actually did."},
            {"role": "user", "content": f"Domain: {domain}\nProblem: {problem}"}
        ],
        "temperature": 0.2
    }
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
    return data["choices"][0]["message"]["content"]
