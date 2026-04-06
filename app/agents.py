import re
from datetime import datetime, timedelta

def planner_agent(user_input: str):
    plan = [
        "Extract tasks and deadlines from the user request",
        "Generate a short working note summary",
        "Create task records in the database",
        "Schedule time blocks around important commitments",
        "Return a final structured workflow response"
    ]
    return plan

def notes_agent(user_input: str):
    compact = " ".join(user_input.split())
    if len(compact) > 180:
        compact = compact[:177] + "..."
    return f"User wants help organizing work: {compact}"

def _split_tasks(user_input: str):
    chunks = re.split(r',| and | then ', user_input, flags=re.IGNORECASE)
    cleaned = [c.strip(" .") for c in chunks if c.strip()]
    return cleaned[:5] if cleaned else [user_input]

def task_agent(user_input: str):
    raw = _split_tasks(user_input)
    tasks = []
    for item in raw:
        priority = "high" if any(k in item.lower() for k in ["today", "urgent", "important", "submit", "bootcamp"]) else "medium"
        tasks.append({"title": item[:120], "priority": priority, "status": "pending", "due_at": "today" if "today" in user_input.lower() else None})
    return tasks

def schedule_agent(user_input: str):
    now = datetime.now()
    start = now.replace(hour=21, minute=0, second=0, microsecond=0)
    blocks = [
        {"title": "Project build sprint", "starts_at": start.isoformat(), "ends_at": (start + timedelta(hours=2)).isoformat(), "source": "calendar-mcp"},
        {"title": "PPT and demo prep", "starts_at": (start + timedelta(hours=2, minutes=15)).isoformat(), "ends_at": (start + timedelta(hours=3, minutes=30)).isoformat(), "source": "calendar-mcp"}
    ]
    if "bootcamp" in user_input.lower():
        tomorrow = now + timedelta(days=1)
        bootcamp_start = tomorrow.replace(hour=10, minute=0, second=0, microsecond=0)
        blocks.append({"title": "Bootcamp", "starts_at": bootcamp_start.isoformat(), "ends_at": (bootcamp_start + timedelta(hours=2)).isoformat(), "source": "calendar-mcp"})
    return blocks
