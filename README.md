# Document RAG Assistant

A fully deployable, production-ready Retrieval-Augmented Generation (RAG) system capable of answering questions from uploaded documents.

## 🚀 Overview

This project transforms a standard Q&A bot into a robust **Document Assistant**. Users can upload **PDF** or **TXT** files, and the system intelligently chunks, embeds, and retrieves relevant context to answer user queries with high accuracy.

**Key Features:**
- 📄 **Universal Ingestion**: Support for `.txt` and `.pdf` documents.
- 🧠 **Smart RAG Pipeline**: Recursive character splitting and FAISS vector search.
- 🤖 **OpenAI Integration**: Uses standard OpenAI Embeddings (`text-embedding-3-small`) and GPT-4o-mini.
- 🎨 **Modern UI**: React-based frontend with file dropzone and chat interface.
- ☁️ **Cloud Ready**: Designed for easy deployment on Render, Railway, or Vercel.

## 🏗 Architecture

1. **Frontend**: React + Vite
   - Provides an intuitive interface for file uploading.
   - Real-time chat interface with streaming-like experience.
2. **Backend**: FastAPI
   - `POST /upload`: Handles file parsing (PyPDF/Text), chunking, and vector storage.
   - `POST /ask`: Performs semantic search and generates answers using context.
3. **Vector Database**: FAISS (Facebook AI Similarity Search)
   - Efficient local vector storage for fast retrieval.

## 🛠 Tech Stack

- **Language**: Python 3.10+, JavaScript (Node.js)
- **Frameworks**: FastAPI, React
- **ML/AI**: LangChain, OpenAI, FAISS
- **Utilities**: PyPDF, python-multipart

## 🏃‍♂️ Running Locally

### Prerequisites
- Python 3.9+ installed
- Node.js 16+ installed
- OpenAI API Key

### Backend Setup
```bash
cd backend
# Create virtual env (optional but recommended)
python -m venv venv
.\venv\Scripts\activate  # Windows
# source venv/bin/activate # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload
```
The API will run at `http://localhost:8000`.

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
The UI will run at `http://localhost:5173`.

## 📦 Deployment

### Backend (Render/Railway)
1. Push this repository to GitHub.
2. Connect to Render/Railway.
3. Set Build Command: `pip install -r backend/requirements.txt`
4. Set Start Command: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`
5. Add Environment Variable: `OPENAI_API_KEY`.

### Frontend (Vercel)
1. Push to GitHub.
2. Import project in Vercel.
3. Set Root Directory to `frontend`.
4. Add Environment Variable: `VITE_API_BASE_URL` (Set to your deployed backend URL).

## ℹ️ Migration Note
This project replaces the legacy "YouTube RAG" system. The switch to direct document uploads ensures:
- **Reliability**: No dependency on third-party scraping tools (yt-dlp) or YouTube API limits.
- **Compliance**: Fully compliant data processing without unauthorized downloading.
- **Flexibility**: Support for private documents (PDFs, notes) beyond public videos.
