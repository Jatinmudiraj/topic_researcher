import requests
import time

BASE_URL = "http://localhost:8000"

def run_test_pipeline(topic_name):
    print(f"\n--- 🧪 Testing Pipeline for: {topic_name} ---")
    try:
        # Step 1: Create Topic
        res = requests.post(f"{BASE_URL}/topics/", json={"topic_name": topic_name, "max_sources": 5})
        if res.status_code == 200:
            topic_id = res.json()['topic_id']
            print(f"✅ Created topic ID: {topic_id}")
            
            # Step 2: Run Pipeline
            pipeline_res = requests.post(f"{BASE_URL}/timeline/{topic_id}/run-pipeline")
            if pipeline_res.status_code == 200:
                print(f"📡 Pipeline started for: {topic_name}")
            else:
                print(f"❌ Failed to start pipeline: {pipeline_res.text}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

if __name__ == "__main__":
    run_test_pipeline("Bhopal gas tragedy")
