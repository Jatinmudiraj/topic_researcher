import os
import requests
import yt_dlp
import hashlib
from pathlib import Path
from typing import List, Dict, Set
from googlesearch import search

class MediaService:
    def __init__(self, base_output_dir: str = "output"):
        self.base_output_dir = Path(base_output_dir)
        self.hash_file = self.base_output_dir / ".downloaded_hashes.json"
        self.downloaded_hashes: Set[str] = self._load_hashes()

    def _load_hashes(self) -> Set[str]:
        if self.hash_file.exists():
            import json
            try:
                with open(self.hash_file, 'r') as f:
                    return set(json.load(f))
            except: pass
        return set()

    def _save_hashes(self):
        import json
        with open(self.hash_file, 'w') as f:
            json.dump(list(self.downloaded_hashes), f)

    def get_topic_dir(self, topic: str) -> Path:
        safe_name = "".join(x for x in topic if x.isalnum() or x in " -_").strip().replace(" ", "_")
        topic_path = self.base_output_dir / safe_name
        topic_path.mkdir(parents=True, exist_ok=True)
        (topic_path / "images").mkdir(exist_ok=True)
        (topic_path / "videos").mkdir(exist_ok=True)
        return topic_path

    def download_images(self, topic: str, limit: int = 20, extra_urls: List[str] = None):
        """Compulsory Image Fetcher: Uses Bing (Primary), Wiki (Secondary), Scrapes (Extra)."""
        from app.services.bing_media_service import BingMediaService
        from app.services.wiki_media_service import WikiMediaService
        bing = BingMediaService()
        wiki = WikiMediaService()
        extra_urls = extra_urls or []
        
        topic_dir = self.get_topic_dir(topic)
        img_dir = topic_dir / "images"
        print(f"🖼️ Compulsory image fetch for: {topic}")
        
        count = 0
        seen = set()
        unique_urls = []
        
        # 1. 🔵 Emergency Primary: Bing (Durable/Reliable)
        print(f"📡 Querying Bing for: {topic}...")
        bing_urls = bing.get_bing_images(topic, limit=limit + 10)
        for u in bing_urls:
            if u not in seen:
                unique_urls.append(u)
                seen.add(u)
        
        # 2. 🟢 Secondary: Wikipedia (High-res)
        if len(unique_urls) < limit:
            print(f"📡 Querying Wikipedia for: {topic}...")
            wiki_urls = wiki.get_wiki_images(topic, limit=limit)
            for u in wiki_urls:
                if u not in seen:
                    unique_urls.append(u)
                    seen.add(u)

        # 3. 🟡 Last Resort: DDG + Scraped
        unique_urls.extend([u for u in extra_urls if u not in seen])

        # Download Loop
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.69 Safari/537.36"
        }
        wikipedia_429_count = 0
        for url in unique_urls:
            if count >= limit: break
            
            # Skip Wikipedia if it's blocking us
            if "upload.wikimedia.org" in url and wikipedia_429_count > 2:
                continue

            try:
                # 🛠️ Wikipedia Quality Upscaler
                import re
                if "upload.wikimedia.org" in url and "/thumb/" in url:
                    url = re.sub(r'/(\d+)px-', '/1000px-', url)
                
                # Filter small images
                px_match = re.search(r'/(\d+)px-', url)
                if px_match and int(px_match.group(1)) < 150: continue

                # ⏱️ Safety delay
                import time
                time.sleep(1.8)
                
                print(f"📡 Downloading [{count+1}/{limit}]: {url[:60]}...")
                res = requests.get(url, headers=headers, timeout=12, stream=True)
                
                if res.status_code == 200:
                    content = res.content
                    if len(content) < 5000: continue
                    
                    h = hashlib.md5(content).hexdigest()
                    if h in self.downloaded_hashes:
                        continue
                    
                    ext = url.split('.')[-1].split('?')[0].lower()
                    if ext not in ['jpg', 'jpeg', 'png', 'webp']: ext = 'jpg'
                    
                    filename = f"img_{count+1}_{h[:8]}.{ext}"
                    with open(img_dir / filename, 'wb') as f:
                        f.write(content)
                    
                    self.downloaded_hashes.add(h)
                    self._save_hashes()
                    count += 1
                    print(f"✅ Saved Compulsory: {filename}")
                elif res.status_code == 429:
                    print(f"⚠️ 429 Ratelimit. Skipping source pool.")
                    if "upload.wikimedia.org" in url:
                        wikipedia_429_count += 3 # Effectively skip all Wiki for this topic
                    time.sleep(5)
                else:
                    pass
            except: continue
        print(f"🏁 Finished image collection for {topic}: {count}/{limit} images saved.")

    def download_videos(self, topic: str, limit: int = 1):
        """Downloads videos using DuckDuckGo Video Search + yt-dlp."""
        from duckduckgo_search import DDGS
        topic_dir = self.get_topic_dir(topic)
        video_dir = topic_dir / "videos"
        
        print(f"🎥 Searching for videos for: {topic}")
        video_urls = []
        try:
            with DDGS() as ddgs:
                results = list(ddgs.videos(f"{topic} summary", max_results=10))
                for r in results:
                    url = r['content']
                    if 'youtube.com' in url or 'vimeo.com' in url:
                        video_urls.append(url)
                    if len(video_urls) >= limit: break
        except Exception as e:
            print(f"Error searching for videos: {e}")

        ydl_opts = {
            'format': 'best[height<=480]', # Standard def for efficiency
            'outtmpl': str(video_dir / '%(title)s.%(ext)s'),
            'max_downloads': limit,
            'quiet': True,
            'no_warnings': True
        }
        
        for url in video_urls:
            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.download([url])
                print(f"✅ Downloaded video from {url}")
            except Exception as e:
                print(f"⚠️ Failed to download video {url}: {e}")

media_service = MediaService()
