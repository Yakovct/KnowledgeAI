from fastapi import FastAPI
from app.routes.uploads import router as upload_router
from app.routes.chats import router as chat_router
from app.routes.conversations import router as conversation_router
from fastapi.middleware.cors import CORSMiddleware
from app.services.retriever import initialize_retriever
from app.routes import messages 
from app.routes import documents

app = FastAPI()
app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:3000"
    ],

    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(conversation_router)
app.include_router(messages.router)
app.include_router(documents.router)
@app.on_event("startup")
def startup_event():

    initialize_retriever()


@app.get("/")
def root():
    return {"message": "Knowledge Assistant Backend Running"}