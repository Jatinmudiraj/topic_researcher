import os
import requests
from typing import List, Dict
from app.api.routes_topics import Topic

class DiscoveryService:
    def __init__(self):
        # We can add explicit source lists here as well
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

    def expand_topic(self, topic_name: str) -> List[str]:
        """Expands the topic into various search queries to increase hit probability."""
        expansions = [
            topic_name,
            f"{topic_name} complete history timeline",
            f"{topic_name} key events and dates",
            f"{topic_name} timeline since 1900",
            f"{topic_name} significant milestones",
            f"{topic_name} summary facts and major occurrences"
        ]
        return expansions

    def discover_urls(self, topic: Topic, num_results: int = 20) -> List[str]:
        """Finds source URLs for the given topic. Uses multiple queries to improve depth."""
        from googlesearch import search
        
        all_urls = set()
        expanded_queries = self.expand_topic(topic.topic_name)
        
        # We use a broader range of queries for reliability
        for query in expanded_queries[:4]:
            print(f"📡 Researching: {query}")
            try:
                # Iterate for up to num_results hits
                for url in search(query, stop=num_results, pause=2.0):
                    # Filter out non-article social domains
                    if any(x in url.lower() for x in [
                        'youtube.com', 'twitter.com', 'facebook.com', 
                        'instagram.com', 'linkedin.com', 'pinterest.com', 
                        'reddit.com', 'quora.com', 'tiktok.com'
                    ]):
                        continue
                    
                    all_urls.add(url)
                    if len(all_urls) >= num_results: 
                        break
            except Exception as e:
                print(f"⚠️ Search error for query '{query}': {e}")
            
            # Brief sleep to avoid hitting rate limits
            import time
            time.sleep(1.0)
            
            if len(all_urls) >= num_results:
                 break
        
        # Always include Wikipedia as a guaranteed reliable source
        wiki_url = f"https://en.wikipedia.org/wiki/{topic.topic_name.replace(' ', '_')}"
        all_urls.add(wiki_url)
        
        print(f"✅ Found {len(all_urls)} potential research sources.")
        return list(all_urls)

discovery_service = DiscoveryService()
