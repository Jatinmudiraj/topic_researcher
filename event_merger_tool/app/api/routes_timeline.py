from fastapi import APIRouter, BackgroundTasks, HTTPException
from typing import List, Dict
import os
import json

from app.api.routes_topics import TOPICS_DB
from app.services.discovery_service import discovery_service
from app.services.fetch_parse_service import fetch_service, parse_service
from app.services.date_extractor import date_extractor
from app.services.event_extractor import event_extractor
from app.services.deduplicate_service import deduplicate_service
from app.services.writer_service import writer_service
from app.services.media_service import media_service

router = APIRouter()

# Simple in-memory storage for MVP
TIMELINE_STORE = {
    "sources": {}, # topic_id -> List[Dict]
    "events": {},  # topic_id -> List[Dict]
    "timelines": {}  # topic_id -> List[Dict]
}

@router.post("/{topic_id}/run-pipeline")
async def run_timeline_pipeline(topic_id: str, background_tasks: BackgroundTasks):
    """Step 1-12 Pipeline flow logic."""
    if topic_id not in TOPICS_DB:
        raise HTTPException(status_code=404, detail="Topic not found")
        
    topic = TOPICS_DB[topic_id]
    
    # We run the pipeline in the background to avoid blocking
    background_tasks.add_task(execute_timeline_pipeline, topic)
    
    return {"status": "started", "topic_id": topic_id, "message": "Non-LLM Timeline Pipeline is running."}

def execute_timeline_pipeline(topic):
    topic_id = topic.topic_id
    
    # Step 1: Discover Sources (Module B)
    print(f"--- Pipeline Step 1-3: Source Discovery for {topic.topic_name} ---")
    urls = discovery_service.discover_urls(topic)
    
    # Step 2: Fetch & Parse (Module C)
    print(f"--- Pipeline Step 4: Content Collection ---")
    sources = []
    scraped_image_urls = []
    for url in urls[:10]: # Up to 10 for MVP
        html = fetch_service.fetch_url(url)
        if html:
            parsed = parse_service.parse_html(html, url)
            source = {
                "source_id": f"src_{len(sources)+1}",
                "topic_id": topic_id,
                "url": url,
                "title": parsed.get('title', "Untitled"),
                "content": parsed.get('content', "")
            }
            sources.append(source)
            scraped_image_urls.extend(parsed.get('image_urls', []))
    TIMELINE_STORE["sources"][topic_id] = sources

    # Step 3: Event Extraction (Modules D, E, F)
    print(f"--- Pipeline Step 5-8: Date and Event Extraction (Rule-based) ---")
    all_raw_events = []
    for source in sources:
        extracted = event_extractor.extract_events_from_text(source['content'], source['source_id'])
        for ev in extracted:
            ev['topic_id'] = topic_id
        all_raw_events.extend(extracted)
    TIMELINE_STORE["events"][topic_id] = all_raw_events
    
    # Step 4: Resolve (Steps 9-11)
    print(f"--- Pipeline Step 9-11: Date grouping and Duplicate Merging ---")
    merged_timeline = deduplicate_service.merge_duplicate_events(all_raw_events)
    # Sort chronologically
    merged_timeline.sort(key=lambda x: x.get('normalized_date', '9999-99-99'))
    TIMELINE_STORE["timelines"][topic_id] = merged_timeline

    # Step 5: Export (Step 12)
    print(f"--- Pipeline Step 12: Exporting timeline.txt, events.json, sources.csv ---")
    writer_service.write_timeline_txt(topic.topic_name, merged_timeline)
    writer_service.write_events_json(topic.topic_name, merged_timeline)
    writer_service.write_sources_csv(topic.topic_name, sources)
    
    # Step 6: Media Collection
    print(f"--- Pipeline Step 13: Collecting Images and Videos (Higher Limits) ---")
    media_service.download_images(topic.topic_name, limit=20, extra_urls=scraped_image_urls)
    media_service.download_videos(topic.topic_name, limit=5)
    
    print(f"--- Timeline Generator Pipeline Complete! ---")

@router.get("/{topic_id}/status")
def get_timeline_status(topic_id: str):
    sources = len(TIMELINE_STORE["sources"].get(topic_id, []))
    events = len(TIMELINE_STORE["events"].get(topic_id, []))
    timeline_len = len(TIMELINE_STORE["timelines"].get(topic_id, []))
    
    return {
        "topic_id": topic_id,
        "sources_collected": sources,
        "raw_events_found": events,
        "timeline_merged_count": timeline_len,
        "files_outputted": timeline_len > 0
    }

@router.get("/{topic_id}/timeline")
def get_final_timeline(topic_id: str):
    timeline = TIMELINE_STORE["timelines"].get(topic_id, [])
    if not timeline:
        raise HTTPException(status_code=404, detail="Timeline not yet generated")
    return timeline
