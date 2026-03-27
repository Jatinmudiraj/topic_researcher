import requests
from typing import List

class WikiMediaService:
    def __init__(self):
        self.api_url = "https://en.wikipedia.org/w/api.php"
        self.headers = {"User-Agent": "EventMergerBot/1.0 (geeta@example.com)"}

    def get_wiki_images(self, topic: str, limit: int = 20) -> List[str]:
        """Improved Wikipedia Image fetcher."""
        image_urls = []
        try:
            # 1. First, search for the best-matching page
            search_params = {
                "action": "query",
                "format": "json",
                "list": "search",
                "srsearch": topic,
                "srlimit": 1
            }
            res = requests.get(self.api_url, params=search_params, headers=self.headers, timeout=10)
            data = res.json()
            search_results = data.get('query', {}).get('search', [])
            if not search_results:
                return []
            
            best_title = search_results[0]['title']
            print(f"📡 Wikipedia matched '{topic}' to '{best_title}'")
            
            # 2. Get images from this page
            img_params = {
                "action": "query",
                "format": "json",
                "prop": "images|pageimages",
                "titles": best_title,
                "pithumbsize": 1000,
                "imlimit": 50
            }
            res = requests.get(self.api_url, params=img_params, headers=self.headers, timeout=10)
            data = res.json()
            page = list(data.get('query', {}).get('pages', {}).values())[0]
            
            # 🟢 Thumbnails are best
            if 'thumbnail' in page:
                image_urls.append(page['thumbnail']['source'])
                
            # 🟢 Collect from images list
            images_list = page.get('images', [])
            file_titles = []
            for im in images_list:
                ititle = im.get('title', '')
                if ititle.startswith('File:'):
                    if any(x in ititle.lower() for x in ['icon', 'logo', 'portal', 'commons-logo', 'symbol', 'stub', '.svg', '.ogv', '.ogg']):
                        continue
                    file_titles.append(ititle)
            
            # Batch query image info (up to 50 at a time)
            if file_titles:
                for i in range(0, len(file_titles), 50):
                    batch = file_titles[i:i+50]
                    info_params = {
                        "action": "query",
                        "format": "json",
                        "prop": "imageinfo",
                        "titles": "|".join(batch),
                        "iiprop": "url"
                    }
                    info_res = requests.get(self.api_url, params=info_params, headers=self.headers, timeout=10)
                    info_data = info_res.json()
                    info_pages = info_data.get('query', {}).get('pages', {}).values()
                    for ip in info_pages:
                        if len(image_urls) >= limit: break
                        url = ip.get('imageinfo', [{}])[0].get('url')
                        if url and any(url.lower().endswith(ext) for ext in ['.jpg', '.jpeg', '.png']):
                            image_urls.append(url)
                    if len(image_urls) >= limit: break
                        
        except Exception as e:
            print(f"⚠️ Wikipedia Media Error for {topic}: {e}")
            
        return image_urls

# Update the media_service to use this
