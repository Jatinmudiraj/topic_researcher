import requests
import re
from typing import List

class BingMediaService:
    def __init__(self):
        self.headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.69 Safari/537.36"}

    def get_bing_images(self, topic: str, limit: int = 10) -> List[str]:
        """Simple Bing image scraper for emergency fallback."""
        image_urls = []
        try:
            url = f"https://www.bing.com/images/search?q={topic}&form=HDRSC2&first=1&tsc=ImageHoverTitle"
            res = requests.get(url, headers=self.headers, timeout=10)
            if res.status_code == 200:
                # Bing stores image URLs in m="{\"mid\":\"...\",\"murl\":\"HTTP://...\"}"
                # We find HTTP links ending in image extensions
                matches = re.findall(r'murl&quot;:&quot;(https?://[^&]*\.(?:jpg|jpeg|png))&quot;', res.text)
                for m in matches:
                    if m not in image_urls:
                        image_urls.append(m)
                    if len(image_urls) >= limit: break
        except Exception as e:
            print(f"⚠️ Bing Media Error for {topic}: {e}")
            
        return image_urls
