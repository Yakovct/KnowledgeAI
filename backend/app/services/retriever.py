import json
from langchain_core.documents import Document
import os
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


ensemble_retriever = None


def initialize_retriever():

    global ensemble_retriever

    if not os.path.exists("chunk_store.json"):

        print("No chunk store found yet")

        return

    try:
        with open(
            "chunk_store.json",
            "r",
            encoding="utf-8"
        ) as f:

            chunks = json.load(f)

    except (
        FileNotFoundError,
        json.JSONDecodeError
    ):
        print("No valid chunk store found")
        return

    docs = []

    for chunk in chunks:
        docs.append(
            Document(
                page_content=chunk["content"],
                metadata=chunk["metadata"]
            )
        )

    # No documents left
    if not docs:
        print("Knowledge base is empty.")
        ensemble_retriever = None
        return

    # BM25
    bm25_retriever = BM25Retriever.from_documents(docs)
    bm25_retriever.k = 5

    # Embeddings
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Vector store
    vectorstore = Chroma(
        collection_name="knowledge_base",
        persist_directory="./chroma_db",
        embedding_function=embedding_model,
    )

    vector_retriever = vectorstore.as_retriever(
        search_kwargs={"k": 5}
    )

    # Hybrid retriever
    ensemble_retriever = EnsembleRetriever(
        retrievers=[
            bm25_retriever,
            vector_retriever,
        ],
        weights=[0.5, 0.5],
    )

    print("Retriever initialized successfully.")


def retrieve_chunks(query):
    global ensemble_retriever

    if ensemble_retriever is None:
        return []

    results = ensemble_retriever.invoke(query)

    formatted_results = []

    for doc in results:

        formatted_results.append({
            "content": doc.page_content,
            "metadata": doc.metadata
        })
    print(f"\nQuery: {query}")

    for i, doc in enumerate(results):
        print(f"\nDOC {i}")
        print(
            "SOURCE:",
            doc.metadata.get("source")
        )

    return formatted_results

