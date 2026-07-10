from fastapi import APIRouter
from pydantic import BaseModel

from app.services.chat_service import generate_answer


router = APIRouter()


# -----------------------------
# REQUEST BODY
# -----------------------------

class ChatRequest(BaseModel):
    conversation_id: int
    query: str

@router.post("/chat")
def chat(request: ChatRequest):

    response = generate_answer(
        request.conversation_id,
        request.query,
    )

    return response