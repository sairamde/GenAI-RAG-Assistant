#  Production-Grade RAG Assistant  
### (HuggingFace + FAISS + LangChain + FastAPI + React)

---

## Project Overview

This project implements a **Production-Grade Retrieval-Augmented Generation (RAG) Assistant**.

Instead of allowing the LLM to guess answers, this system:
1. Retrieves relevant company policy data from a private knowledge base.
2. Uses semantic search with embeddings.
3. Generates answers strictly from retrieved context.
4. Prevents hallucination.

The system is built using:

- HuggingFace Embeddings
- FAISS Vector Database
- LangChain Community
- Google Gemini LLM
- FastAPI Backend
- React Frontend

---

## Architecture

User (Frontend - React)
↓
FastAPI Backend
↓
Retriever (FAISS)
↓
HuggingFace Embeddings
↓
Gemini LLM
↓
Response to User


##  Project Structure

GENAI_ASSIGNMENT/
│
├── backend/
│ ├── data/
│ │ ├── docs.json
│ │ └── faiss_index/
│ │
│ ├── ingest.py
│ ├── main.py
│ ├── memory.py
│ ├── requirements.txt
│ └── .env
│
├── frontend/
│ ├── src/
│ ├── package.json
│ ├── vite.config.js
│ └── index.html
│
├── genairagenv/
└── README.md





---

##  Technologies Used

###  Backend
- FastAPI
- LangChain (Community)
- FAISS
- HuggingFace Embeddings
- Google Gemini (LLM)
- Python 3.11

###  Frontend
- React (Vite)
- Axios
- JavaScript

---

##  How RAG Works in This Project

1. Company policies are stored in `docs.json`
2. `ingest.py`:
   - Splits documents into chunks
   - Generates embeddings
   - Stores vectors in FAISS
3. User asks question from frontend
4. Backend:
   - Retrieves top relevant chunks
   - Sends context to Gemini
   - Returns answer
5. Model answers only using retrieved data

---

git clone <your-repo-url>
cd GENAI_ASSIGNMENT


---

###  Setup Backend


cd backend


Create virtual environment:


python -m venv genairagenv
genairagenv\Scripts\activate


Install dependencies:


pip install -r requirements.txt


---

###  Add Gemini API Key

Create `.env` file inside backend:


GOOGLE_API_KEY=your_api_key_here


---

###  Build FAISS Index


python ingest.py


You should see:


 FAISS index created successfully!


---

### Run Backend Server


uvicorn main:app --reload


Backend runs on:


http://127.0.0.1:8000


---

###  Setup Frontend

Open new terminal:


cd frontend
npm install
npm run dev


Frontend runs on:


http://localhost:5173


---

##  Example Test Questions

- What is the LIC leave policy?
- How long does claim settlement take?
- What is the grace period for premium payment?
- Is customer data confidential?
- How many days can employees work remotely?

Out-of-context test:

- What is LIC share price?
- Who is LIC chairman?

System correctly responds:

> "I don't have enough information."

---

##  Hallucination Prevention

Prompt explicitly restricts model:


Use ONLY the context provided.
If answer not found, say "I don't have enough information."


This ensures production-safe responses.

---

##  Key Features

 Retrieval-Augmented Generation  
 Semantic Search  
 Vector Database  
 Chunking with Overlap  
 API-based Architecture  
 Frontend Chat UI  
 Session-based Memory  
 Clean Project Structure  

---

## Future Improvements

- Add document upload API
- Add database integration
- Add Redis for persistent memory
- Add authentication
- Deploy to cloud (Render / AWS / Azure)
- Add streaming responses

---

## Conclusion

This project demonstrates a full-stack, production-grade GenAI RAG assistant using modern AI architecture. It ensures accurate, reliable, and hallucination-free responses by combining retrieval and generation techniques.

---

##  Developed By

Your Name  
GenAI Assignment Project  
Year: 2026
