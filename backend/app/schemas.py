from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class InspirationBase(BaseModel):
    title: str
    content: str
    type: str
    tags: Optional[str] = None

class InspirationCreate(InspirationBase):
    pass

class InspirationUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    type: Optional[str] = None
    tags: Optional[str] = None

class InspirationResponse(InspirationBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
