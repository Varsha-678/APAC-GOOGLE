from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from . import models, schemas
from .agents import planner_agent, notes_agent, task_agent, schedule_agent

Base.metadata.create_all(bind=engine)
app = FastAPI(title="CampusFlow AI", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok", "project": "CampusFlow AI"}

@app.post("/run-workflow", response_model=schemas.WorkflowResponse)
def run_workflow(payload: schemas.WorkflowRequest, db: Session = Depends(get_db)):
    plan = planner_agent(payload.user_input)
    note_summary = notes_agent(payload.user_input)
    task_items = task_agent(payload.user_input)
    schedule_items = schedule_agent(payload.user_input)

    db_tasks = []
    for task in task_items:
        row = models.Task(**task)
        db.add(row)
        db.flush()
        db.refresh(row)
        db_tasks.append(row)

    db_note = models.Note(source_text=payload.user_input, summary=note_summary)
    db.add(db_note)

    db_schedules = []
    for item in schedule_items:
        row = models.Schedule(**item)
        db.add(row)
        db.flush()
        db.refresh(row)
        db_schedules.append(row)

    final_message = "Workflow completed across planner, task, notes, and schedule agents."
    log = models.WorkflowLog(
        user_request=payload.user_input,
        planner_output=" | ".join(plan),
        task_output=str(task_items),
        schedule_output=str(schedule_items),
        final_response=final_message,
    )
    db.add(log)
    db.commit()

    return {
        "plan": plan,
        "tasks_created": db_tasks,
        "schedule_created": db_schedules,
        "notes_summary": note_summary,
        "message": final_message,
    }

@app.get("/tasks", response_model=list[schemas.TaskOut])
def get_tasks(db: Session = Depends(get_db)):
    return db.query(models.Task).order_by(models.Task.id.desc()).all()

@app.get("/schedule", response_model=list[schemas.ScheduleOut])
def get_schedule(db: Session = Depends(get_db)):
    return db.query(models.Schedule).order_by(models.Schedule.id.desc()).all()
