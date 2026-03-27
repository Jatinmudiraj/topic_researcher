# Topic Researcher (Event Merger Tool)

A robust, non-LLM research engine designed to automatically **expand topics into search queries**, discover historical timelines, and extract key events from across the web. This tool is built for high reliability and deep information mining without the hallucinations often found in generative AI.

---

## 🎨 Features

*   **Intelligent Topic Expansion:** Automatically generates multiple search variants (History, Timeline, Key Facts) for any given topic to maximize search depth.
*   **Source Discovery:** Crawls Google and Wikipedia to find the most relevant articles, while filtering out social media noise (Twitter, Facebook, etc.).
*   **Parsing & Extraction:** Robust HTML parsing using BeautifulSoup to extract clean text and relevant images.
*   **Timeline Generation:** A FastAPI-based engine that processes raw web data into structured timeline events (requires additional pipeline modules).
*   **Environment Isolated:** Ready-to-use virtual environment setup script provided.

---

## 🚀 Quick Start (Automated Setup)

Run the following command to set up the environment, install dependencies, and prepare the project structure:

```bash
chmod +x setup.sh
./setup.sh
```

---

## 📂 Project Structure

*   `setup.sh`: Automated environment and folder setup.
*   `event_merger_tool/`:
    *   `app/api/`: FastAPI route definitions.
    *   `app/services/`: Core logic (Discovery, Fetching, Parsing).
    *   `requirements.txt`: Python package list.
*   `logs/`: Local execution logs.
*   `output/`: Research results storage.

---

## 🛠️ Usage

### 1. Start the API Server
```bash
source venv/bin/activate
cd event_merger_tool
python -m app.main
```

### 2. Research a Topic
Once the server is running, you can send POST requests to `/timeline/pipeline` with your target topic name.

---

*Authored and Maintained for Jatin Mudiraj.*
*Powered by Antigravity AI.*
