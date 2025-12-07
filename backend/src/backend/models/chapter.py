from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime


class ChapterBase(BaseModel):
    module_id: str  # UUID as string
    title: str
    slug: str
    content: str
    order: int
    overview: Optional[str] = None
    concepts: Optional[Dict[str, Any]] = None
    examples: Optional[Dict[str, Any]] = None
    exercises: Optional[Dict[str, Any]] = None
    assessments: Optional[Dict[str, Any]] = None


class ChapterCreate(ChapterBase):
    pass


class ChapterUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    content: Optional[str] = None
    order: Optional[int] = None
    overview: Optional[str] = None
    concepts: Optional[Dict[str, Any]] = None
    examples: Optional[Dict[str, Any]] = None
    exercises: Optional[Dict[str, Any]] = None
    assessments: Optional[Dict[str, Any]] = None


class Chapter(ChapterBase):
    id: str  # UUID as string
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True