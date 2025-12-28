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

def create_vector_store(transcript_data: dict):
    # Clear existing DB
    if os.path.exists(DB_DIR):
        shutil.rmtree(DB_DIR)

    transcript_text = transcript_data["text"]
    metadata = transcript_data["metadata"]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=200,
        separators=["\n\n", "\n", ".", " "]
    )

    chunks = splitter.split_text(transcript_text)
    
    # Create metadata list for each chunk
    metadatas = [metadata for _ in chunks]

    # Create FAISS vector store
    vectorstore = FAISS.from_texts(
        texts=chunks,
        embedding=get_embedding_model(),
        metadatas=metadatas
    )
    
    # Save to disk
    vectorstore.save_local(DB_DIR)

    return len(chunks)
