import json
import urllib.error
import urllib.request

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import AIAskRequest, AIHistoryResponse

OLLAMA_BASE_URL = "http://127.0.0.1:11434"
OLLAMA_MODEL = "llama3.2:1b"
OLLAMA_TIMEOUT_SECONDS = 60

router = APIRouter(prefix="/ai", tags=["ai"])


def ask_ollama(question: str) -> str:
    payload = json.dumps(
        {
            "model": OLLAMA_MODEL,
            "prompt": question,
            "stream": False,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        f"{OLLAMA_BASE_URL}/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=OLLAMA_TIMEOUT_SECONDS) as response:
            body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Ollama returned HTTP {exc.code}.",
        ) from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Could not connect to local Ollama service.",
        ) from exc

    try:
        data = json.loads(body)
    except json.JSONDecodeError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Invalid JSON response from Ollama.",
        ) from exc

    answer = data.get("response")
    if not isinstance(answer, str) or not answer.strip():
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Ollama returned an empty or invalid response.",
        )
    return answer.strip()


@router.post("/ask", response_model=AIHistoryResponse, status_code=status.HTTP_201_CREATED)
def ask_ai(payload: AIAskRequest, db: Session = Depends(get_db)) -> AIHistoryResponse:
    answer = ask_ollama(payload.question)
    return crud.create_ai_history(
        db=db,
        question=payload.question,
        answer=answer,
        model=OLLAMA_MODEL,
    )


@router.get("/history", response_model=list[AIHistoryResponse])
def list_ai_history(db: Session = Depends(get_db)) -> list[AIHistoryResponse]:
    return crud.get_ai_history(db)
