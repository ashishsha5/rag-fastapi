from fastapi import FastAPI
from pydantic import BaseModel
from app.rag_engine import RAGEngine

app = FastAPI(title="RAG API")
rag = RAGEngine()

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return {"status": "RAG API is running"}

@app.post("/ask")
def ask(q: Question):
    result = rag.ask(q.question)
    return result