from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

class TopicBase(BaseModel):
    topic_name: str
    category: Optional[str] = "general"
    language: Optional[str] = "English"
    style: Optional[str] = "documentary"
    duration_minutes: Optional[int] = 8

class TopicCreate(TopicBase):
    pass

class Topic(TopicBase):
    topic_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=datetime.now)

    class Config:
        from_attributes = True
