from pydantic import BaseModel
from typing import List, Optional

class WorkflowRequest(BaseModel):
    user_input: str

class TaskOut(BaseModel):
    id: int
    title: str
    priority: str
    status: str
    due_at: Optional[str] = None
    class Config:
        from_attributes = True

class ScheduleOut(BaseModel):
    id: int
    title: str
    starts_at: str
    ends_at: str
    source: str
    class Config:
        from_attributes = True

class WorkflowResponse(BaseModel):
    plan: List[str]
    tasks_created: List[TaskOut]
    schedule_created: List[ScheduleOut]
    notes_summary: str
    message: str
