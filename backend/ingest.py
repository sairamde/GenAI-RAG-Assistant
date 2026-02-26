import json
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document

# Load docs
with open("data/docs.json", "r") as f:
    docs = json.load(f)

documents = [
    Document(page_content=doc["content"], metadata={"title": doc["title"]})
    for doc in docs
]

# Chunking
splitter = RecursiveCharacterTextSplitter(
    chunk_size=400,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

# Embedding model
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create FAISS
vector_db = FAISS.from_documents(chunks, embedding)

vector_db.save_local("data/faiss_index")

print(" FAISS index created successfully!")