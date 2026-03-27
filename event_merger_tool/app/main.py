import uvicorn
from fastapi import FastAPI
from app.api import routes_topics, routes_timeline

app = FastAPI(title="Event Merger Tool: Topic-to-Timeline Engine", version="1.0.0")

# Include routes
app.include_router(routes_topics.router, prefix="/topics", tags=["Topics"])
app.include_router(routes_timeline.router, prefix="/timeline", tags=["Timeline Pipeline"])

@app.get("/")
def home():
    return {"message": "Welcome to the Event Merger Tool (Non-LLM Research Engine)"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
