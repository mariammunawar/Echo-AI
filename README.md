# 🛍️ Customer Feedback Intelligence System

A 4-agent agentic AI pipeline that analyzes customer reviews and support tickets.

## Agent Pipeline

```
Raw Feedback → Sentiment → Topic Clustering → Urgency Classifier → Insight Generator
```

| Agent | Role |
|---|---|
| Sentiment Agent | Classifies each feedback as positive / negative / neutral |
| Topic Clustering Agent | Groups feedback into coherent product themes |
| Urgency Classifier | Flags critical issues needing immediate attention |
| Insight Generator | Synthesizes executive-level findings |

## Project Structure

```
customer_feedback_intelligence/
├── main.py                   # FastAPI app + all endpoints
├── requirements.txt
├── .env.example
├── agents/
│   └── feedback_agents.py    # All 4 agent functions
└── models/
    └── schemas.py            # Pydantic I/O models
```

## Setup

```bash
# 1. Clone / unzip the project
cd customer_feedback_intelligence

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your API key
cp .env.example .env
# Edit .env and paste your Anthropic API key

# 5. Run the server
python main.py
```

Server starts at: http://localhost:8000  
Swagger docs at:  http://localhost:8000/docs

## API Endpoints

### POST `/analyze-feedback`
Runs the full 4-agent pipeline.

**Request:**
```json
{
  "feedback": [
    "App crashes every time I checkout!",
    "Love the new UI, much cleaner.",
    "Delivery took 3 weeks, unacceptable."
  ]
}
```

**Response:**
```json
{
  "sentiment": { "positive": 1, "negative": 2, "neutral": 0, "items": [...] },
  "topics": { "topics": [{ "name": "App Stability", "count": 1, "examples": [...] }] },
  "urgency": { "flags": [{ "issue": "App crashing at checkout", "level": "critical" }] },
  "insights": { "insights": ["Checkout flow has critical stability issues affecting conversion..."] }
}
```

### POST `/top-issues`
Shortcut — returns only urgency-flagged issues.

### POST `/analyze-feedback/sentiment`
Run only the Sentiment Agent.

### POST `/analyze-feedback/topics`
Run only the Topic Clustering Agent.

## Tech Stack

- **FastAPI** — API layer
- **Anthropic SDK** — Claude claude-sonnet-4-20250514 for all agents
- **Pydantic v2** — structured, validated outputs
- **python-dotenv** — environment config
