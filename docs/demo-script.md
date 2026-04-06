# 3-Minute Demo Script

Hello everyone, this is CampusFlow AI, a multi-agent productivity assistant built for the APAC GenAI Academy challenge.

The system accepts one natural-language request and coordinates multiple agents to complete a real workflow.

Here I send: “Tomorrow I have a bootcamp at 10 AM, finish my PPT by evening, and remind me to revise ADK before 8 PM.”

First, the Planner Agent converts the request into workflow steps.
Second, the Task Agent creates actionable task records with priorities.
Third, the Notes Agent summarizes the user intent.
Fourth, the Schedule Agent creates calendar-style time blocks.

All outputs are saved in the database, and the API returns one structured JSON response.

Then I open the tasks endpoint and the schedule endpoint to show stored results.

This project satisfies the challenge by using a primary coordinator, multiple sub-agents, structured storage, MCP-based tools, multi-step execution, and API deployment on Cloud Run.

Thank you.
