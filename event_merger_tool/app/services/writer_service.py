import json
import csv
import os
from typing import List, Dict
from pathlib import Path

class WriterService:
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def get_topic_dir(self, topic: str) -> Path:
        safe_name = "".join(x for x in topic if x.isalnum() or x in " -_").strip().replace(" ", "_")
        topic_path = self.output_dir / safe_name
        topic_path.mkdir(parents=True, exist_ok=True)
        return topic_path

    def write_timeline_txt(self, topic: str, events: List[Dict]):
        """Writes high-quality human-readable timeline.txt."""
        topic_dir = self.get_topic_dir(topic)
        with open(topic_dir / f"timeline.txt", 'w') as f:
            f.write(f"TOPIC: {topic}\n")
            f.write("=" * 50 + "\n\n")
            
            # Group events for final sorting
            events.sort(key=lambda x: x.get('normalized_date', '9999-99-99'))
            
            last_date = None
            for ev in events:
                date = ev['normalized_date']
                if date != last_date:
                    f.write("\n" + "=" * 50 + "\n")
                    f.write(f"DATE: {date}\n")
                    f.write("=" * 50 + "\n\n")
                    last_date = date
                
                f.write(f"Event: {ev['event_text']}\n")
                f.write(f"Sources: {', '.join(ev.get('supporting_source_ids', []))}\n\n")

    def write_events_json(self, topic: str, events: List[Dict]):
        """Writes machine-readable output."""
        topic_dir = self.get_topic_dir(topic)
        with open(topic_dir / f"events.json", 'w') as f:
            json.dump(events, f, indent=4)

    def write_sources_csv(self, topic: str, sources: List[Dict]):
        """Tracks discovered sources for traceability."""
        topic_dir = self.get_topic_dir(topic)
        keys = sources[0].keys() if sources else []
        with open(topic_dir / f"sources.csv", 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(sources)

writer_service = WriterService()
