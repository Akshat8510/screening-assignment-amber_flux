from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
import uuid

app = FastAPI(title="Agent Discovery API", version="1.0")

# --- In-Memory Databases ---
agents_db = []
usage_history = []
processed_request_ids = set() # Idempotency: prevents double-counting

# --- Models ---
class Agent(BaseModel):
    name: str = Field(..., example="DocParser")
    description: str = Field(..., example="Extracts structured data from PDFs")
    endpoint: str = Field(..., example="https://api.example.com/parse")

class UsageRecord(BaseModel):
    caller: str
    target: str
    units: int
    request_id: str

# --- Helper: Keyword Extraction (REQ 4 Bonus) ---
def get_tags_from_desc(description: str) -> List[str]:
    # Simple logic: extract words > 3 chars as search tags
    return list({word.strip(",.").lower() for word in description.split() if len(word) > 3})

# --- REQ 1: Agent Registry ---
@app.post("/agents")
async def register_agent(agent: Agent):
    # Check if name is taken
    if any(a['name'].lower() == agent.name.lower() for a in agents_db):
        raise HTTPException(status_code=400, detail="Agent already exists")
    
    agent_data = agent.model_dump()
    agent_data["tags"] = get_tags_from_desc(agent.description)
    agents_db.append(agent_data)
    return {"message": "Agent registered", "agent": agent_data}

@app.get("/agents")
async def list_agents():
    return agents_db

@app.get("/search")
async def search_agents(q: str = Query(..., description="Query for name or description")):
    query = q.lower()
    # Matches against name OR description
    results = [
        a for a in agents_db 
        if query in a['name'].lower() or query in a['description'].lower()
    ]
    return results

# --- REQ 2: Usage Logging ---
@app.post("/usage")
async def log_usage(record: UsageRecord):
    # Idempotency check: Don't process the same ID twice
    if record.request_id in processed_request_ids:
        return {"status": "skipped", "message": "Duplicate request_id"}

    # Validation: Ensure the target agent actually exists
    if not any(a['name'] == record.target for a in agents_db):
        raise HTTPException(status_code=404, detail="Target agent not found")

    # Log the usage
    usage_history.append(record.model_dump())
    processed_request_ids.add(record.request_id)
    
    return {"status": "success", "message": "Usage logged"}

@app.get("/usage-summary")
async def get_summary():
    # Aggregate usage per target agent
    summary = {}
    for entry in usage_history:
        target = entry['target']
        summary[target] = summary.get(target, 0) + entry['units']
    return summary
@app.get("/")
async def root():
    return {"message": "Agent Discovery API is running. Go to /docs for interactive testing."}