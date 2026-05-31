import os
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from models.schemas import FeedbackInput, AnalysisResult
from agents.feedback_agents import (
    sentiment_agent,
    topic_clustering_agent,
    urgency_classifier_agent,
    insight_generator_agent,
)

app = FastAPI(
    title="Customer Feedback Intelligence API",
    description="4-agent pipeline: Sentiment → Topic Clustering → Urgency → Insights",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Serve UI ───────────────────────────────────────────────────────────────────

@app.get("/")
def serve_ui():
    return FileResponse("index.html")


# ── Health check ───────────────────────────────────────────────────────────────



# ── Main endpoint: full pipeline ───────────────────────────────────────────────

@app.post("/analyze-feedback", response_model=AnalysisResult)
def analyze_feedback(body: FeedbackInput):
    if not body.feedback:
        raise HTTPException(status_code=400, detail="feedback list cannot be empty")
    if len(body.feedback) > 100:
        raise HTTPException(status_code=400, detail="max 100 feedback items per request")

    sentiment = sentiment_agent(body.feedback)
    topics    = topic_clustering_agent(body.feedback)
    urgency   = urgency_classifier_agent(body.feedback, topics)
    insights  = insight_generator_agent(sentiment, topics, urgency)

    return AnalysisResult(
        sentiment=sentiment,
        topics=topics,
        urgency=urgency,
        insights=insights,
    )


# ── Individual agent endpoints ─────────────────────────────────────────────────

@app.post("/analyze-feedback/sentiment", response_model=dict)
def run_sentiment(body: FeedbackInput):
    return sentiment_agent(body.feedback).model_dump()


@app.post("/analyze-feedback/topics", response_model=dict)
def run_topics(body: FeedbackInput):
    return topic_clustering_agent(body.feedback).model_dump()


@app.post("/top-issues", response_model=dict)
def top_issues(body: FeedbackInput):
    topics  = topic_clustering_agent(body.feedback)
    urgency = urgency_classifier_agent(body.feedback, topics)
    return urgency.model_dump()


# ── Run ────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)