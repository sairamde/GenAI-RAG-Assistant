import os
from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain

from memory import get_history, update_history


# FastAPI App

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Load FAISS

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = FAISS.load_local(
    "data/faiss_index",
    embedding,
    allow_dangerous_deserialization=True
)

retriever = vector_db.as_retriever(search_kwargs={"k": 3})


# LLM

def load_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.2
    )

# Prompt Template

prompt = ChatPromptTemplate.from_template(
    """
    You are a company assistant.
    Use ONLY the context below.
    If answer not found, say "I don't have enough information."

    Chat History:
    {chat_history}

    Context:
    {context}

    Question:
    {input}

    Answer:
    """
)

# Request Model

class ChatRequest(BaseModel):
    sessionId: str
    message: str

# Chat Endpoint

@app.post("/api/chat")
def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message required")

    llm = load_llm()

    document_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, document_chain)

    history = get_history(request.sessionId)

    # Format history
    history_text = "\n".join(
        [f"User: {h['user']}\nAssistant: {h['assistant']}" for h in history]
    )

    response = rag_chain.invoke({
        "input": request.message,
        "chat_history": history_text
    })

    answer = response.get("answer", "No answer found")

    update_history(request.sessionId, request.message, answer)

    return {
        "reply": answer,
        "retrievedChunks": 3
    }