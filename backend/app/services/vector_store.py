from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
import uuid
import json
import os

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma(
    collection_name="knowledge_base",
    persist_directory="./chroma_db",
    embedding_function=embedding_model
)

CHUNK_STORE = "chunk_store.json"


def save_chunks_locally(chunks):

    existing_chunks = []

    # Load existing chunks if file exists
    if os.path.exists(CHUNK_STORE):

        with open(
            CHUNK_STORE,
            "r",
            encoding="utf-8"
        ) as f:

            existing_chunks = json.load(f)

    # Add new chunks
    existing_chunks.extend(chunks)

    # Save back to file
    with open(
        CHUNK_STORE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            existing_chunks,
            f,
            indent=2
        )

    print("Chunks saved locally")

def store_chunks(chunks):
    print("Saving chunks locally...")

    texts = []
    metadatas = []
    ids = []

    for chunk in chunks:
        texts.append(chunk["content"])
        metadatas.append(chunk["metadata"])
        ids.append(str(uuid.uuid4()))

    vectorstore.add_texts(
        texts=texts,
        metadatas=metadatas,
        ids=ids
    )

    print("Stored in Chroma")
    print(
    "Total vectors:",
    vectorstore._collection.count()
    )   

    save_chunks_locally(chunks)

def delete_document(filename: str):
    print(f"Deleting vectors for {filename}...")

    vectorstore._collection.delete(
        where={
            "source": filename
        }
    )

    print("Vectors deleted.")

def delete_chunks_locally(filename: str):

    if not os.path.exists(CHUNK_STORE):
        return

    with open(
        CHUNK_STORE,
        "r",
        encoding="utf-8",
    ) as f:

        chunks = json.load(f)

    chunks = [
        chunk
        for chunk in chunks
        if chunk["metadata"]["source"] != filename
    ]

    with open(
        CHUNK_STORE,
        "w",
        encoding="utf-8",
    ) as f:

        json.dump(
            chunks,
            f,
            indent=2,
        )

    print(f"Removed local chunks for {filename}")