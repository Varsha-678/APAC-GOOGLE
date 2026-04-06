# CampusFlow AI

CampusFlow AI is a multi-agent productivity assistant built for the Hack2Skill APAC GenAI Academy challenge. It converts natural-language requests into coordinated actions across planning, tasks, notes, and schedules through an API-first architecture.

## Why this project fits the problem statement
- Primary orchestrator coordinates sub-agents.
- Structured data is stored in a relational database.
- Multiple tools are integrated through an MCP-compatible mock server.
- Multi-step workflows are executed from a single user request.
- The system is deployable as an API on Cloud Run.

## Agent architecture
- Planner Agent: breaks down intent into workflow steps.
- Task Agent: creates actionable task records with priorities.
- Schedule Agent: generates calendar-style time blocks.
- Notes Agent: creates short summaries and extracts intent.
- Root Coordinator: merges outputs and returns a single workflow result.

## API endpoints
- `GET /health`
- `POST /run-workflow`
- `GET /tasks`
- `GET /schedule`

## Sample request
```json
{
  "user_input": "Tomorrow I have a bootcamp at 10 AM, finish my PPT by evening, and remind me to revise ADK before 8 PM."
}
```

## Sample response highlights
- Workflow plan generated.
- Tasks stored in SQLite.
- Schedule blocks created.
- Notes summarized.
- Final response returned as JSON.

## Local run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Cloud Run deployment
```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/campusflow-ai
gcloud run deploy campusflow-ai --image gcr.io/YOUR_PROJECT_ID/campusflow-ai --platform managed --region asia-south1 --allow-unauthenticated
```

## Demo flow
1. Send a messy productivity request.
2. Show the workflow JSON.
3. Show `/tasks` and `/schedule` data.
4. Explain how each sub-agent contributed.
5. Show Cloud Run URL and GitHub repo.

## Suggested repo structure
- `app/` FastAPI backend and agents
- `mcp_server/` mock MCP tool server
- `docs/` PPT content, demo script, submission notes

