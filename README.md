# YouTube RAG Assistant 🤖📺

> **Ask questions from any YouTube video and get AI-powered answers instantly.**

![Project Status](https://img.shields.io/badge/Status-Production%20Ready-success)
![Tech Stack](https://img.shields.io/badge/Stack-FastAPI%20|%20React%20|%20LangChain%20|%20OpenAI-blue)

## 📖 Introduction

The **YouTube RAG (Retrieval-Augmented Generation) Assistant** is a full-stack application that allows users to chat with YouTube videos. By pasting a video URL, the system extracts the transcript, processes it into semantic chunks, and allows users to ask natural language questions. The AI responds with accurate answers anchored in the video's content, provided with specific timestamped sources.

## 🚀 Problem Statement

Video content is dense and difficult to search. Finding specific information in a 2-hour lecture or a long tutorial requires tedious scrubbing and watching. Standard keyword search often fails to capture context or answer complex questions like "What was the main conclusion?" or "How does X compare to Y?".

## 💡 Solution Overview

This project implements a **RAG Pipeline** to solve this:
1.  **Ingestion**: Robustly extracts transcripts from YouTube videos using `yt-dlp`.
2.  **Indexing**: splits text into context-aware chunks and generates vector embeddings using **OpenAI**.
3.  **Storage**: Stores high-dimensional vectors in a local **FAISS** index for millisecond-latency retrieval.
4.  **Retrieval & Generation**: When a user asks a question, the system retrieves the most relevant transcript segments and feeds them to **GPT-4o-mini** to generate a precise answer.

## ✨ Key Features

-   **🎥 Seamless Video Processing**: Works with almost any public YouTube video.
-   **💬 Natural Language Q&A**: Ask questions in plain English.
-   **🧠 Context-Aware Answers**: Uses state-of-the-art OpenAI embeddings for specialized retrieval.
-   **🔍 Source Citation**: Every answer includes the exact transcript segments used.
-   **⚡ Real-Time UI**: Responsive React frontend with optimistic updates and error handling.
-   **🛡️ Robust Error Handling**: Gracefully handles network issues, missing transcripts, and processing failures.

## 🛠️ Tech Stack

### Backend
-   **Framework**: FastAPI (Python)
-   **Orchestration**: LangChain
-   **LLM & Embeddings**: OpenAI (GPT-4o / text-embedding-3-small)
-   **Vector Logic**: FAISS (Facebook AI Similarity Search)
-   **Transcript Engine**: yt-dlp (Custom Wrapper)

### Frontend
-   **Framework**: React (Vite)
-   **Styling**: Modern CSS / Animation (Framer Motion)
-   **State Management**: React Hooks
-   **Icons**: Lucide React

## 🏗️ System Architecture

```mermaid
graph TD
    User[User] -->|Paste URL| Frontend[React Frontend]
    User -->|Ask Question| Frontend
    
    Frontend -->|POST /process| Backend[FastAPI Backend]
    Frontend -->|POST /ask| Backend
    
    subgraph "Processing Pipeline"
        Backend -->|Fetch| Transcript[Transcript Engine]
        Transcript -->|Text| Chunker[Recursive Splitter]
        Chunker -->|Chunks| Embed[OpenAI Embeddings]
        Embed -->|Vectors| VectorDB[(FAISS Index)]
    end
    
    subgraph "RAG Inference"
        Backend -->|Query| VectorDB
        VectorDB -->|Retrieved Context| LLM[OpenAI GPT-4o]
        LLM -->|Answer| Backend
    end
```

## 📂 Project Structure

```bash
youtube-rag-assistant/
├── backend/
│   ├── main.py              # FastAPI entry point & endpoints
│   ├── models.py            # Pydantic data models
│   ├── rag_query.py         # RAG logic (Search + Generation)
│   └── utils/
│       ├── embedding_store.py # Vector DB management (Chunking/Indexing)
│       └── yt_transcript.py   # Robust transcript extraction
├── frontend/
│   ├── src/
│   │   ├── api/             # Axios client config
│   │   ├── components/      # ChatPanel, VideoPanel
│   │   └── App.jsx          # Main UI Layout
│   └── vite.config.js
├── vector_db/               # Local vector storage (Generated)
├── .env                     # Environment variables
└── requirements.txt         # Python dependencies
```

## ⚙️ Setup & Installation

### Prerequisites
-   Python 3.9+
-   Node.js 16+
-   OpenAI API Key

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/youtube-rag-assistant.git
cd youtube-rag-assistant
```

### 2. Backend Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Frontend Setup
```bash
cd frontend
npm install
```

### 4. Environment Variables
Create a `.env` file in the root directory:
```properties
# .env
OPENAI_API_KEY=sk-your-openai-api-key-here
```

## 🚀 How to Run

### Step 1: Start Backend Server
```bash
# In the root directory (with venv activated)
uvicorn backend.main:app --reload
```
*Server will start at `http://127.0.0.1:8000`*

### Step 2: Start Frontend UI
```bash
# In the /frontend directory
npm run dev
```
*UI will allow access at `http://localhost:5173`*

## 🔌 API Endpoints

| Method | Endpoint | Description | Body |
| :--- | :--- | :--- | :--- |
| `POST` | `/process` | Extracts transcript & builds vector index | `{"url": "https://..."}` |
| `POST` | `/ask` | Retrieves context & generates answer | `{"question": "..."}` |
| `POST` | `/reset` | Clears the current vector database | `None` |

## 🧪 Future Improvements

-   **Multi-Video Support**: Maintain a library of indexed videos.
-   **Conversation Memory**: Allow follow-up questions (Chat History).
-   **Metadata Filtering**: Filter answers by timestamps or speakers.
-   **Docker Support**: Containerize the application for easy deployment.

---

**Developed with ❤️ by [Your Name]**
