from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.session import Base

class Topic(Base):
    __tablename__ = "topics"
    id = Column(Integer, primary_key=True, index=True)
    topic_id = Column(String, unique=True, index=True)
    topic_name = Column(String)
    category = Column(String)
    language = Column(String)
    style = Column(String)
    duration_minutes = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

class Source(Base):
    __tablename__ = "sources"
    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(String, unique=True, index=True)
    topic_id = Column(String, index=True)
    url = Column(String)
    site_name = Column(String)
    title = Column(String)
    content = Column(String)
    reliability_score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(String, unique=True, index=True)
    topic_id = Column(String, index=True)
    event_title = Column(String)
    event_date = Column(String)
    description = Column(String)
    actors = Column(JSON) # List of actors
    importance = Column(String)
    confidence = Column(Float)
    evidence_source_ids = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)

class Script(Base):
    __tablename__ = "scripts"
    id = Column(Integer, primary_key=True, index=True)
    script_id = Column(String, unique=True, index=True)
    topic_id = Column(String, index=True)
    outline = Column(JSON)
    final_script = Column(String)
    version = Column(Integer)
    generated_at = Column(DateTime, default=datetime.utcnow)
