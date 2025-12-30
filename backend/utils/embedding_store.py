import os
import shutil
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

DB_DIR = "vector_db"

# Ensure we use the same embedding model everywhere
def get_embedding_model():
    return OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

def create_vector_store(text: str, filename: str):
    # Clear existing DB
    if os.path.exists(DB_DIR):
        shutil.rmtree(DB_DIR)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500, 
        chunk_overlap=100,
        separators=["\n\n", "\n", ".", " "]
    )

    chunks = splitter.split_text(text)
    
    # Create metadata list for each chunk
    metadatas = [{"source": filename} for _ in chunks]

    # Create FAISS vector store
    vectorstore = FAISS.from_texts(
        texts=chunks,
        embedding=get_embedding_model(),
        metadatas=metadatas
    )
    
    # Save to disk
    vectorstore.save_local(DB_DIR)

    return len(chunks)
