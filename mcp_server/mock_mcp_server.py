from fastapi import FastAPI

app = FastAPI(title="CampusFlow Mock MCP Server")

@app.get("/tools")
def tools():
    return {
        "tools": [
            {"name": "calendar.create_event", "description": "Create calendar events"},
            {"name": "tasks.create_task", "description": "Create task records"},
            {"name": "notes.summarize", "description": "Summarize notes into action items"}
        ]
    }

@app.post("/calendar/create_event")
def create_event(payload: dict):
    return {"status": "created", "tool": "calendar.create_event", "payload": payload}

@app.post("/tasks/create_task")
def create_task(payload: dict):
    return {"status": "created", "tool": "tasks.create_task", "payload": payload}

@app.post("/notes/summarize")
def summarize(payload: dict):
    text = payload.get("text", "")
    return {"status": "ok", "summary": f"Summary: {text[:120]}"}
