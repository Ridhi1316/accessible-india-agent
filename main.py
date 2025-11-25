from fastapi import FastAPI
from pydantic import BaseModel
from agent_orchestrator import AgentOrchestrator

app = FastAPI(title="Accessible India Agent")
orch = AgentOrchestrator()

class ChatRequest(BaseModel):
    user_id: str
    session_id: str
    query: str

@app.post('/chat')
async def chat(req: ChatRequest):
    reply = orch.process(user_id=req.user_id, session_id=req.session_id, query=req.query)
    return {"reply": reply}

@app.get('/health')
def health():
    return {"status":"ok"}









