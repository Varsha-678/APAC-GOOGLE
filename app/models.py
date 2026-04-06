from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from .database import Base

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    priority = Column(String, default="medium")
    status = Column(String, default="pending")
    due_at = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Note(Base):
    __tablename__ = "notes"
    id = Column(Integer, primary_key=True, index=True)
    source_text = Column(Text, nullable=False)
    summary = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Schedule(Base):
    __tablename__ = "schedules"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    starts_at = Column(String, nullable=False)
    ends_at = Column(String, nullable=False)
    source = Column(String, default="calendar-mcp")
    created_at = Column(DateTime, default=datetime.utcnow)

class WorkflowLog(Base):
    __tablename__ = "workflow_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_request = Column(Text, nullable=False)
    planner_output = Column(Text, nullable=False)
    task_output = Column(Text, nullable=False)
    schedule_output = Column(Text, nullable=False)
    final_response = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
