from fastapi import APIRouter

from app.repositories.message_repository import MessageRepository

router = APIRouter(
    prefix="/messages",
    tags=["Messages"],
)

repo = MessageRepository()


@router.get("/{conversation_id}")
def get_messages(conversation_id: int):
    return repo.get_history(conversation_id)