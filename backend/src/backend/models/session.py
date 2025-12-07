from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ConversationSessionBase(BaseModel):
    user_id: Optional[str] = None  # UUID as string
    title: str
    active: bool = True


class ConversationSessionCreate(ConversationSessionBase):
    pass


class ConversationSessionUpdate(BaseModel):
    title: Optional[str] = None
    active: Optional[bool] = None


class ConversationSession(ConversationSessionBase):
    id: str  # UUID as string
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True