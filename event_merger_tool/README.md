# 🎬 YouTube Script Engine: Topic-to-Script Pipeline

This engine implements a professional research and scriptwriting pipeline for YouTube content creators. It automates everything from topic expansion to final fact-checked scripts.

## 🚀 Quick Start

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Setup OpenAI Key**:
   Add your API key to the `.env` file:
   ```env
   OPENAI_API_KEY=sk-xxxx...
   ```

3. **Run the API Server**:
   ```bash
   python -m app.main
   ```

## 🛤️ Pipeline Stages

1.  **Topic Intake**: Submit topics, target language (Hinglish/English), and style.
2.  **Source Discovery**: Automated search for news, Wikipedia, and official sources.
3.  **Content Collection**: Scraping selected articles and reports.
4.  **Event Extraction**: Using LLMs to convert raw text into structured event objects.
5.  **Event Resolution**: Deduplicating and merging events from multiple sources.
6.  **Ranking**: Scoring events by importance, confidence, and centrality.
7.  **Script Planning**: Constructing a narrative outline (Hook, Context, Timeline Blocks).
8.  **Final Writing**: Generating a complete, high-quality script in your requested style.
9.  **Fact-Check**: Internal verification between raw events and generated script.

## 📁 Project Structure

- `app/api/`: REST endpoints for topics, research, and scripts.
- `app/services/`: Core logic for discovery, extraction, and scriptwriting.
- `app/models/`: Pydantic and SQLAlchemy data models.
- `data/`: Local storage for sources and final scripts.

## 💡 Example API Usage

**1. Create a Topic:**
```http
POST /topics/
{
  "topic_name": "Bhopal gas tragedy",
  "language": "Hinglish",
  "style": "documentary with emotional storytelling",
  "duration_minutes": 10
}
```

**2. Run Full Pipeline:**
```http
POST /research/{topic_id}/run-full-pipeline
```

**3. Get Results:**
```http
GET /research/{topic_id}/final-script
```
