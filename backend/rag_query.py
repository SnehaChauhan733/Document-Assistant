# backend/rag_query.py
# backend/rag_query.py

import os
import logging
from typing import Dict

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

load_dotenv()
logger = logging.getLogger(__name__)

# ---------------- CONFIG ----------------
DB_DIR = "vector_db"
EMBED_MODEL = "text-embedding-3-small"
TOP_K = 5

# ---------------- PROMPT ----------------
PROMPT_TEMPLATE = """
You are a helpful AI assistant.
Answer the question using ONLY the context below from a YouTube video transcript.

Context:
{context}

Question:
{question}

If the answer is not present in the context, say:
"I don't know based on the provided video transcript."

Answer:
"""

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template=PROMPT_TEMPLATE
)

# ---------------- LLM ----------------
def get_llm():
    if not os.getenv("OPENAI_API_KEY"):
         raise RuntimeError("OPENAI_API_KEY missing in .env")

    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.0
    )

# ---------------- RAG ----------------
def answer_question(query: str) -> Dict:
    # Use same model as storage
    embedding = OpenAIEmbeddings(model=EMBED_MODEL)

    if not os.path.exists(DB_DIR):
        return {
            "answer": "No processed video found. Please process a video first.",
            "matched_chunks": 0,
            "sources": []
        }

    # Load from FAISS
    # We need allow_dangerous_deserialization=True because we trust our own created DB
    vectordb = FAISS.load_local(
        DB_DIR,
        embedding,
        allow_dangerous_deserialization=True
    )

    # Search
    docs = vectordb.similarity_search(query, k=TOP_K)

    if not docs:
        return {
            "answer": "I don't know based on the provided video transcript.",
            "matched_chunks": 0,
            "sources": []
        }

    context = "\n\n".join(d.page_content for d in docs)

    sources = []
    for i, d in enumerate(docs):
        sources.append({
            "index": i,
            "metadata": d.metadata,
            "snippet_preview": d.page_content[:200]
        })

    llm = get_llm()
    final_prompt = prompt.format(context=context, question=query)

    try:
        response = llm.invoke(final_prompt)
        answer = response.content
    except Exception as e:
        logger.error(e)
        answer = f"LLM error: {str(e)}"

    return {
        "answer": answer,
        "matched_chunks": len(docs),
        "sources": sources
    }
