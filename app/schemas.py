from datetime import datetime
from pydantic import BaseModel

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

class PostResposne(PostBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True # because by default pydantic model reads data if it is a dictionary but we are returning sqlalchemy model