import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict

class FetchService:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

    def fetch_url(self, url: str) -> Optional[str]:
        """Fetches the raw HTML of a URL."""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.text
        except Exception as e:
            print(f"Error fetching {url}: {e}")
        return None

class ParseService:
    def parse_html(self, html: str, url: str) -> Dict[str, str]:
        """Extracts clean article text and image URLs."""
        from urllib.parse import urljoin
        soup = BeautifulSoup(html, 'html.parser')
        
        # Metadata extraction
        title = soup.title.string.strip() if soup.title else "Untitled"
        
        # Extract images before decommissioning tags
        image_urls = []
        for img in soup.find_all('img'):
            src = img.get('src') or img.get('data-src')
            if src:
                abs_url = urljoin(url, src)
                if any(ext in abs_url.lower() for ext in ['.jpg', '.jpeg', '.png']):
                    # Filter out obvious icons/trackers
                    if any(x in abs_url.lower() for x in ['icon', 'logo', 'ads', 'tracker', 'sprite']):
                        continue
                    image_urls.append(abs_url)

        # Remove noisy elements for text extraction
        for element in soup(["script", "style", "nav", "footer", "header", "aside", "form"]):
            element.decompose()
        
        # Rule: Paragraph-first extraction
        paragraphs = []
        for tag in soup.find_all(['p', 'h1', 'h2', 'h3', 'li']):
            text = tag.get_text().strip()
            if len(text) > 30 and len(text.split()) > 5:
                text = ' '.join(text.split())
                paragraphs.append(text)

        full_text = "\n\n".join(paragraphs)
        
        return {
            "title": title,
            "url": url,
            "content": full_text,
            "image_urls": list(set(image_urls)) # Final unique set
        }

fetch_service = FetchService()
parse_service = ParseService()
