import logging
import shutil
import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .utils.yt_transcript import get_transcript
from .utils.embedding_store import create_vector_store, DB_DIR
from .rag_query import answer_question
from .models import VideoURL, Query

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



@app.post("/process")
def process_video(data: VideoURL):
    logger.info(f"Processing video URL: {data.url}")
    try:
        transcript_data = get_transcript(data.url)
        total_chunks = create_vector_store(transcript_data)
        logger.info(f"Video processed successfully. Chunks created: {total_chunks}")

        return {
            "message": "Video processed successfully!",
            "chunks_created": total_chunks,
            "video_title": transcript_data["metadata"]["title"]
        }
    except Exception as e:
        logger.error(f"Error processing video: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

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
