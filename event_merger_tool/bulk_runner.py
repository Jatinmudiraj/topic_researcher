import requests
import time
from pathlib import Path

BASE_URL = "http://localhost:8000"
TOPICS_FILE = Path("topics.txt")

def run_bulk_pipeline():
    if not TOPICS_FILE.exists():
        print("❌ topics.txt not found.")
        return

    with open(TOPICS_FILE, 'r') as f:
        topics = [line.strip() for line in f if line.strip()]

    print(f"🚀 Found {len(topics)} topics in topics.txt. Starting research pipeline...")

    for topic_name in topics:
        print(f"\n--- 📝 Registering Topic: {topic_name} ---")
        try:
            # Step 1: Create Topic
            res = requests.post(f"{BASE_URL}/topics/", json={"topic_name": topic_name, "max_sources": 10})
            if res.status_code == 200:
                topic_id = res.json()['topic_id']
                print(f"✅ Created topic ID: {topic_id}")
                
                # Step 2: Run Pipeline
                pipeline_res = requests.post(f"{BASE_URL}/timeline/{topic_id}/run-pipeline")
                if pipeline_res.status_code == 200:
                    print(f"📡 Pipeline started for: {topic_name}")
                else:
                    print(f"❌ Failed to start pipeline: {pipeline_res.text}")
            else:
                print(f"❌ Failed to create topic: {res.text}")
        except Exception as e:
            print(f"❌ Connection error: {e}")
        
        # Wait a bit before next topic to avoid overwhelming the system
        time.sleep(1)

if __name__ == "__main__":
    # Ensure server is running before executing
    run_bulk_pipeline()
