from fastapi import UploadFile, HTTPException
import pypdf
import io

async def extract_text_from_file(file: UploadFile) -> str:
    """
    Extracts text from an uploaded file (PDF or TXT).
    """
    content_type = file.content_type
    filename = file.filename

    # Basic validation
    if not filename:
        raise HTTPException(status_code=400, detail="Filename is missing")

    text = ""

    try:
        # Determine file type based on extension or content-type
        if filename.lower().endswith(".pdf") or content_type == "application/pdf":
            # Handle PDF
            content = await file.read()
            pdf_file = io.BytesIO(content)
            reader = pypdf.PdfReader(pdf_file)
            
            # Extract text from all pages
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
                    
        elif filename.lower().endswith(".txt") or content_type == "text/plain":
            # Handle Text file
            content = await file.read()
            # Attempt to decode utf-8, fallback could be added if needed
            text = content.decode("utf-8")
            
        else:
            raise HTTPException(
                status_code=400, 
                detail="Unsupported file type. Please upload a .txt or .pdf file."
            )

        # Final check for empty content
        if not text or not text.strip():
            raise HTTPException(
                status_code=400, 
                detail="The uploaded file appears to be empty or text could not be extracted."
            )

        return text

    except Exception as e:
        # Re-raise HTTP exceptions, wrap others
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=400, detail=f"Error processing file: {str(e)}")
