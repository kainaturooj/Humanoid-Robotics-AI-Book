from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class QueryFeedback(str, Enum):
    positive = "positive"
    negative = "negative"


class QueryLogBase(BaseModel):
    session_id: str  # UUID as string
    query_text: str
    retrieved_chunks: List[str]  # List of chunk IDs
    response_text: str
    grounded_confidence: float  # 0.0-1.0
    user_feedback: Optional[QueryFeedback] = None


class QueryLogCreate(QueryLogBase):
    pass


class QueryLogUpdate(BaseModel):
    user_feedback: Optional[QueryFeedback] = None
    grounded_confidence: Optional[float] = None


class QueryLog(QueryLogBase):
    id: str  # UUID as string
    created_at: datetime

    class Config:
        from_attributes = True