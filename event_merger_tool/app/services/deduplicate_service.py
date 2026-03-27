from rapidfuzz import fuzz
from typing import List, Dict
from collections import defaultdict

class DeduplicateService:
    def __init__(self, threshold: int = 75):
        self.threshold = threshold

    def merge_duplicate_events(self, events: List[Dict]) -> List[Dict]:
        """Groups all events by date and merges similar ones."""
        # 1. Group by normalized date
        by_date = defaultdict(list)
        for ev in events:
            date = ev.get('normalized_date', 'UNKNOWN_DATE')
            by_date[date].append(ev)
            
        merged_timeline = []
        
        # 2. Merge similar events within each date
        for date, date_events in by_date.items():
            # Basic fuzzy grouping
            date_merged = []
            for ev in date_events:
                found_match = False
                for existing in date_merged:
                    # Check similarity with existing event in same date
                    similarity = fuzz.token_set_ratio(ev['event_text'], existing['event_text'])
                    if similarity >= self.threshold:
                        # Merge supporting sources
                        existing['supporting_source_ids'] = list(set(existing['supporting_source_ids'] + [ev['source_id']]))
                        # (Optional) If current one is longer, keep it?
                        if len(ev['event_text']) > len(existing['event_text']):
                           existing['event_text'] = ev['event_text']
                        found_match = True
                        break
                
                if not found_match:
                    date_merged.append({
                        "normalized_date": date,
                        "event_text": ev['event_text'],
                        "supporting_source_ids": [ev['source_id']],
                        "original_dates": [ev.get('original_date_text')]
                    })
            merged_timeline.extend(date_merged)
            
        return merged_timeline

deduplicate_service = DeduplicateService()
