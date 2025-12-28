from pydantic import BaseModel

class VideoURL(BaseModel):
    url: str

class Query(BaseModel):
    question: str
