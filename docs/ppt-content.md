# CampusFlow AI PPT Content

## Slide 1 - Title
CampusFlow AI
Multi-Agent Productivity Assistant using ADK-style orchestration, MCP tools, DB storage, and Cloud Run API deployment.

## Slide 2 - Problem
Users struggle to manage tasks, schedules, and information across fragmented tools.
Single prompts often require multiple steps: extracting tasks, checking calendar availability, creating reminders, and storing context.

## Slide 3 - Solution
CampusFlow AI uses a primary coordinator with planner, task, notes, and schedule agents.
It connects to task, notes, and calendar tools through an MCP-compatible server and persists workflow data in SQLite.

## Slide 4 - Architecture
User Request -> Root Coordinator -> Planner Agent -> Task Agent / Notes Agent / Schedule Agent -> MCP Tools + Database -> Unified API Response

## Slide 5 - Demo Workflow
Input: “Tomorrow I have a bootcamp at 10 AM, finish my PPT by evening, and remind me to revise ADK before 8 PM.”
Output: prioritized tasks, schedule blocks, note summary, and workflow log.

## Slide 6 - Tech Stack
FastAPI, Python, SQLite, SQLAlchemy, Mock MCP Server, Docker, Cloud Run, GitHub.

## Slide 7 - Impact
Saves time, reduces context switching, and demonstrates real multi-agent tool coordination for daily productivity.

## Slide 8 - Future Scope
Real Google Calendar, Keep/Docs integration, personalized prioritization, conflict resolution, and user authentication.
