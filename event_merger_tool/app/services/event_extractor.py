import re
from typing import List, Dict, Optional
from app.services.date_extractor import date_extractor

class EventExtractor:
    def __init__(self):
        # Action verbs that indicate an event occurred
        self.event_verbs = [
            'entered', 'attacked', 'killed', 'died', 'announced', 'confirmed', 
            'reported', 'arrested', 'resigned', 'approved', 'launched', 'opened', 
            'closed', 'released', 'discovered', 'happened', 'occurred', 'witnessed',
            'began', 'started', 'ended', 'formed', 'created', 'named', 'moved',
            'signed', 'passed', 'voted', 'declared', 'reached', 'failed', 'led'
        ]
        self.verb_regex = re.compile(rf"\b(?:{'|'.join(self.event_verbs)})\b", re.IGNORECASE)

    def extract_events_from_text(self, text: str, source_id: str) -> List[Dict]:
        """Splits text into paragraphs and identifies event-like sentences with dates."""
        paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
        events = []
        
        for p_idx, p in enumerate(paragraphs):
            # Check for dates in the paragraph
            dates = date_extractor.extract_dates(p)
            
            # If paragraph has a date, split and check sentences
            if dates:
                sentences = re.split(r'(?<=[.!?])\s+', p)
                current_date = dates[0]['normalized'] # Baseline for this paragraph
                
                for s_idx, s in enumerate(sentences):
                    # Check for explicit date in sentence
                    s_dates = date_extractor.extract_dates(s)
                    if s_dates:
                        current_date = s_dates[0]['normalized']
                    
                    # Rule 1: Sentence has a date
                    # Rule 2: Sentence has an event verb near a date
                    if s_dates or self.verb_regex.search(s):
                        events.append({
                            "source_id": source_id,
                            "event_text": s.strip(),
                            "normalized_date": current_date,
                            "original_date_text": s_dates[0]['original'] if s_dates else dates[0]['original'],
                            "paragraph_index": p_idx,
                            "sentence_index": s_idx
                        })
            # fallback to UNKNOWN_DATE? Skip for now to keep accuracy high
            
        return events

event_extractor = EventExtractor()
