from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.agents.irops_agent import analyze_disruption

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
async def chat(request: ChatRequest):
    try:
        response = await analyze_disruption(request.message)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
