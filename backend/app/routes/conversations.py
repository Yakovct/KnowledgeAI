from fastapi import APIRouter

from app.repositories.conversation_repository import ConversationRepository

router = APIRouter(
    prefix="/conversations",
    tags=["Conversations"],
)

repo = ConversationRepository()


@router.post("/")
def create_conversation():
    return repo.create()


@router.get("/")
def get_conversations():
    return repo.get_all()


@router.get("/{conversation_id}")
def get_conversation(conversation_id: int):
    return repo.get(conversation_id)