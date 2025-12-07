from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum


class ModuleStatus(str, Enum):
    draft = "draft"
    in_review = "in_review"
    published = "published"


class ModuleBase(BaseModel):
    title: str
    slug: str
    description: Optional[str] = None
    order: int
    status: ModuleStatus = ModuleStatus.draft


class ModuleCreate(ModuleBase):
    pass


class ModuleUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None
    order: Optional[int] = None
    status: Optional[ModuleStatus] = None


class Module(ModuleBase):
    id: str  # UUID as string
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True