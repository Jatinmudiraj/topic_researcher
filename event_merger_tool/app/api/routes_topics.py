from fastapi import APIRouter, HTTPException
import uuid
from datetime import datetime
from typing import List, Dict, Optional
from pydantic import BaseModel, Field

# Topics Model for non-LLM engine
class TopicCreate(BaseModel):
    topic_name: str
    max_sources: int = 20

class Topic(BaseModel):
    topic_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    topic_name: str
    max_sources: int
    created_at: datetime = Field(default_factory=datetime.now)

TOPICS_DB: Dict[str, Topic] = {}

router = APIRouter()

@router.post("/", response_model=Topic)
def create_topic(topic_in: TopicCreate):
    """Module A - Topic Intake API"""
    new_topic = Topic(
        topic_name=topic_in.topic_name,
        max_sources=topic_in.max_sources
    )
    TOPICS_DB[new_topic.topic_id] = new_topic
    return new_topic

@router.get("/{topic_id}", response_model=Topic)
def get_topic(topic_id: str):
    if topic_id not in TOPICS_DB:
        raise HTTPException(status_code=404, detail="Topic not found")
    return TOPICS_DB[topic_id]

@router.get("/", response_model=List[Topic])
def list_topics():
    return list(TOPICS_DB.values())
