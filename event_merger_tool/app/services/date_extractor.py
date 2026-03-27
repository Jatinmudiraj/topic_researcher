import re
import dateparser
from datetime import datetime
from typing import List, Optional, Dict

class DateExtractor:
    def __init__(self):
        # Broad regex for dates
        self.date_regex = re.compile(
            r'(\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b)|' # 13/03/1996 or 03-13-1996
            r'(\b\d{4}[/-]\d{1,2}[/-]\d{1,2}\b)|' # 1996/03/13
            r'(\b\d{1,2}\s(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s\d{4}\b)|' # 13 March 1996
            r'(\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s\d{1,2},?\s\d{4}\b)|' # March 13, 1996
            r'(\b\d{4}\b)' # 1996 (Simple regex, will filter in normalize)
        , re.IGNORECASE)

    def extract_dates(self, text: str) -> List[Dict]:
        """Finds all explicit dates in text and normalizes them."""
        results = []
        for match in self.date_regex.finditer(text):
            date_str = match.group(0)
            normalized = self.normalize_date(date_str)
            if normalized:
                results.append({
                    "original": date_str,
                    "normalized": normalized,
                    "location": match.start()
                })
        return results

    def normalize_date(self, date_str: str) -> Optional[str]:
        """Converts various date formats to YYYY-MM-DD."""
        try:
            # First try standard dateparser
            dt = dateparser.parse(date_str, settings={'PREFER_DAY_OF_MONTH': 'first', 'REQUIRE_PARTS': ['year']})
            if dt:
                return dt.strftime("%Y-%m-%d")
        except Exception:
            pass
        return None

date_extractor = DateExtractor()
