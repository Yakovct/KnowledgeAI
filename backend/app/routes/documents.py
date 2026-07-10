from fastapi import APIRouter, HTTPException
import os

from app.repositories.document_repository import DocumentRepository
from app.services.retriever import initialize_retriever
from app.services.vector_store import (
    delete_document,
    delete_chunks_locally,
)

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)

document_repo = DocumentRepository()

UPLOAD_DIR = "uploads"


@router.get("/")
def get_documents():
    return document_repo.get_all()


@router.delete("/{document_id}")
def delete_document_route(document_id: int):

    document = document_repo.get(document_id)

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    filename = document["filename"]

    filepath = os.path.join(
        UPLOAD_DIR,
        filename,
    )

    # Delete uploaded file
    if os.path.exists(filepath):
        os.remove(filepath)

    delete_document(filename)

    delete_chunks_locally(filename)

    document_repo.delete(document_id)

    initialize_retriever()
    return {
        "message": "Document deleted successfully"
    }