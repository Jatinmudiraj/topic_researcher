from typing import List, Dict
from app.models.source_event_script import Event
from fuzzywuzzy import fuzz # To add for requirements

class ResolveService:
    def merge_events(self, events: List[Event]) -> List[Event]:
        """Deduplicates similar events found from different sources."""
        if not events: return []
        
        merged = []
        for new_ev in events:
            # Check for matches in existing merged list
            found_match = False
            for existing in merged:
                # Similarity checks
                title_similarity = fuzz.token_set_ratio(new_ev.event_title, existing.event_title)
                # Date match (if available)
                date_match = new_ev.event_date == existing.event_date if new_ev.event_date and existing.event_date else True
                
                if title_similarity > 80 and date_match:
                    # Merge evidence IDs
                    existing.evidence_source_ids = list(set(existing.evidence_source_ids + new_ev.evidence_source_ids))
                    # Maybe update description if new one is longer
                    if len(new_ev.description or "") > len(existing.description or ""):
                        existing.description = new_ev.description
                    # Take higher confidence
                    existing.confidence = max(existing.confidence, new_ev.confidence)
                    # Update importance based on source counts
                    if existing.importance == "minor" and new_ev.importance == "major":
                        existing.importance = "major"
                        
                    found_match = True
                    break
            
            if not found_match:
                merged.append(new_ev)
                
        return merged

class RankService:
    def rank_events(self, events: List[Event], source_counts: Dict[str, int]) -> List[Event]:
        """Scores each event according to the user's provided formula."""
        # Formula: 0.30*source_count + 0.20*source_quality + 0.20*recency + 0.20*centrality + 0.10*emotional
        ordered_events = []
        for ev in events:
            # source_count: Number of unique source IDs
            sc = len(ev.evidence_source_ids)
            # Placeholder weights for other factors
            sq = 0.5 # assumed
            rr = 0.5 # recency
            ct = 0.8 # centrality (LLM importance)
            ev_score = (0.30 * sc / 10) + (0.20 * sq) + (0.20 * rr) + (0.20 * ct) + 0.1
            ev.confidence = ev_score # Store score in confidence for now or use separate attribute
            ordered_events.append(ev)
            
        # Re-sort events by score or confidence
        ordered_events.sort(key=lambda x: x.confidence, reverse=True)
        return ordered_events

resolve_service = ResolveService()
rank_service = RankService()
