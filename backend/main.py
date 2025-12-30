import logging
import shutil
import os
import sys

# Ensure backend directory is in the path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from utils.file_processing import extract_text_from_file
from utils.embedding_store import create_vector_store, DB_DIR
from rag_query import answer_question
from models import Query

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

@app.get("/")
def read_root():
    return {"status": "online", "message": "Document RAG API is running"}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    logger.info(f"Received file upload: {file.filename}")
    try:
        # Extract text
        text = await extract_text_from_file(file)
        
        # Create vectors
        # Note: create_vector_store performs blocking I/O (FAISS save), 
        # but since we are just doing it simply here, it's fine.
        total_chunks = create_vector_store(text, file.filename)
        
        logger.info(f"Document processed. Chunks: {total_chunks}")
        
        return {
            "message": "Document processed successfully",
            "chunks": total_chunks,
            "filename": file.filename
        }
    except HTTPException as he:
        raise he
    except Exception as e:
        logger.error(f"Error processing file: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ask")
def ask_question(data: Query):
    logger.info(f"Received question: {data.question}")
    try:
        result = answer_question(data.question)
        return result
    except Exception as e:
        logger.error(f"Error answering question: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reset")
def reset_database():
    try:
        if os.path.exists(DB_DIR):
            shutil.rmtree(DB_DIR)
        return {"message": "Database reset successfully"}
    except Exception as e:
        logger.error(f"Error resetting database: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
