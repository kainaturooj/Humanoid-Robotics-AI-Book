from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime


class DocumentChunkBase(BaseModel):
    document_id: str
    content: str
    metadata: Dict[str, Any]
    hash: str


class DocumentChunkCreate(DocumentChunkBase):
    pass


class DocumentChunkUpdate(BaseModel):
    content: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


class DocumentChunk(DocumentChunkBase):
    id: str  # UUID as string
    embedding: Optional[List[float]] = None  # Vector as list of floats
    created_at: datetime

    class Config:
        from_attributes = True