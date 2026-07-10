# AI Knowledge Assistant

A production-oriented Retrieval-Augmented Generation (RAG) application that allows users to upload documents and chat with them using natural language.

Built with **FastAPI**, **Next.js**, **PostgreSQL**, **ChromaDB**, and **LangChain**, the application combines semantic vector search with keyword retrieval to generate grounded, context-aware responses while maintaining persistent conversation history.

---

## Features

### Document Management

- Upload PDF, DOCX, and TXT documents
- Automatic document parsing and chunking
- Semantic embedding generation
- Persistent vector storage using ChromaDB
- Delete documents and automatically remove associated vectors

### Hybrid Retrieval

- Semantic retrieval using ChromaDB
- Keyword retrieval using BM25
- Ensemble Retriever combining both approaches
- Source citations including filename and page number

### Conversational AI

- Persistent conversations stored in PostgreSQL
- Multi-turn conversation memory
- Context-aware responses using previous chat history
- Intent routing for greetings, questions, summaries, and study workflows

### Modern Frontend

- Next.js + React interface
- ChatGPT-inspired chat experience
- Document management page
- Loading states
- Source reference display
- Responsive design

---

# Architecture

```text
                    Next.js Frontend
                           │
                           ▼
                    FastAPI Backend
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
 PostgreSQL           Hybrid Retriever      Groq API
(Messages, Docs)      (BM25 + Chroma)    (Llama 3.3 70B)
        │                  │
        └──────────────► ChromaDB
                     (Vector Embeddings)
```

---

# Tech Stack

## Frontend

- Next.js
- React
- Tailwind CSS

## Backend

- FastAPI
- LangChain
- Alembic
- Psycopg
- Repository Pattern

## AI & Retrieval

- Groq
- Llama 3.3 70B
- ChromaDB
- Sentence Transformers
- BM25
- EnsembleRetriever

## Database

- PostgreSQL (Neon)

---

# Project Structure

```text
AI-Knowledge-Assistant/

├── backend/
│   ├── alembic/
│   ├── app/
│   │   ├── repositories/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── models/
│   │   └── main.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── .env.example
│
└── README.md
```

---

# Retrieval Pipeline

```text
User Query
      │
      ▼
Load Conversation History
      │
      ▼
Hybrid Retrieval
(BM25 + Chroma)
      │
      ▼
Prompt Construction
      │
      ▼
Groq (Llama 3.3 70B)
      │
      ▼
Grounded Response
      │
      ▼
Store Conversation
```

---

# Setup

## Clone the repository

```bash
git clone https://github.com/<your-username>/AI-Knowledge-Assistant.git
cd AI-Knowledge-Assistant
```

---

## Backend

Create a virtual environment.

```bash
cd backend

python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file.

```env
DATABASE_URL=your_database_url

GROQ_API_KEY=your_groq_api_key

GROQ_MODEL=llama-3.3-70b-versatile
```

Run migrations.

```bash
alembic upgrade head
```

Start the backend.

```bash
uvicorn app.main:app --reload
```

---

## Frontend

```bash
cd frontend

npm install
```

Create `.env.local`.

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Run the frontend.

```bash
npm run dev
```

---

# Current Capabilities

- Upload and process documents
- Persistent vector database
- Hybrid semantic and keyword retrieval
- Multi-turn conversations
- Persistent PostgreSQL-backed chat history
- Document management
- Source citations
- Modular backend architecture
- Production-ready API structure

---

# Engineering Highlights

- Repository Pattern
- Service-oriented backend architecture
- Hybrid Retrieval (BM25 + Vector Search)
- Retrieval-Augmented Generation (RAG)
- PostgreSQL conversation persistence
- Vector database integration
- Modular LLM provider abstraction
- Separation of business logic and API routes

---

# Future Improvements

- User authentication
- Multi-user knowledge bases
- Streaming responses
- Conversation sidebar
- Document preview
- Search across uploaded documents
- Drag-and-drop uploads
- Better citation interface
- Monitoring and logging

---

# License

This project is licensed under the MIT License.