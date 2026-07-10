from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

def chunk_documents(docs):

    final_chunks = []

    for doc in docs:

        chunks = splitter.split_text(doc["content"])

        for i, chunk in enumerate(chunks):

            final_chunks.append({
                "content": chunk,
                "metadata": {
                    "source": doc["source"],
                    "page": doc["page"],
                    "chunk_id": i,
                    "type": doc["type"]
                }
            })

    return final_chunks