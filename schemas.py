from pydantic import BaseModel, Field
from datetime import datetime
# from typing 

class BookmarkRead(BaseModel):
    id : int
    title : str
    content : str
    created_at : datetime

class BookmarkCreate(BaseModel):
    title : str = Field(min_length=1, max_length=100)
    content : str = ""

class BookmarkUpdate(BaseModel):
    title: str | None = None
    content : str | None = None