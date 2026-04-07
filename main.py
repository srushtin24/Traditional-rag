from fastapi import FastAPI
from pydantic import BaseModel

# import your existing functions/classes
from chatbot import rag_simple, rag_retriever, llm

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/chat")
def chat(q: Query):
    answer = rag_simple(q.question, rag_retriever, llm)
    return {"answer": answer}