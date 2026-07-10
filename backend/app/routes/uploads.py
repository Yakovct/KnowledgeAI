from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import shutil

from app.services.retriever import initialize_retriever
from app.services.parser import parse_file
from app.services.chunker import chunk_documents
from app.services.vector_store import store_chunks

from app.repositories.document_repository import DocumentRepository

router = APIRouter()

document_repo = DocumentRepository()

UPLOAD_DIR = "uploads"


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename,
    )

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer,
        )

    # Create document entry (processing)
    document = document_repo.create(
        file.filename,
    )

    try:
        docs = parse_file(file_path)

        chunks = chunk_documents(docs)

        store_chunks(chunks)

        initialize_retriever()

        document_repo.update_status(
            document["id"],
            "completed",
        )
        document = document_repo.get(
            document["id"],
        )
        return {
            "filename": file.filename,
            "chunks_created": len(chunks),
            "message": "File processed successfully",
            "document": document,
        }

    except Exception as e:

        document_repo.update_status(
            document["id"],
            "failed",
        )

        raise HTTPException(
            status_code=500,
            detail=f"Upload failed: {str(e)}",
        )