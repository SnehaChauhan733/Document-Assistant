---
description: Run the YouTube RAG Assistant server
---

To run the project, follow these steps:

1.  **Activate your virtual environment** (if not already active):
    -   Windows (PowerShell): `.\venv\Scripts\Activate`
    -   macOS/Linux: `source venv/bin/activate`

2.  **Start the FastAPI Server**:
    Run the following command from the project root (`c:\Users\91700\OneDrive\Desktop\youtube-rag-assistant`):

    ```powershell
    .\venv\Scripts\python.exe -m uvicorn backend.main:app --reload
    ```

3.  **Access the UI**:
    Open your browser and navigate to:
    [http://127.0.0.1:8000](http://127.0.0.1:8000)