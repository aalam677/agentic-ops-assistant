# Agentic Ops Assistant

AI-powered Operations Assistant built using FastAPI, LangGraph, JWT Authentication, Human-in-the-Loop (HITL) approval workflow, and MCP Integration.

## Features

- Ticket Status Lookup
- Server Health Monitoring
- Refund Processing with Approval Workflow
- MCP External Tool Integration
- JWT Authentication
- Role-Based Authorization
- Session Memory
- LangGraph Agent Workflow

## Architecture

Client -> FastAPI -> LangGraph -> Tools / HITL / MCP

## APIs

### POST /login
Returns JWT token.

### POST /chat
Send messages to the agent.

### POST /approve
Approve or reject sensitive actions.

### GET /status/{session_id}
Returns conversation state.

## Tools

1. get_ticket_status(ticket_id)
2. check_server_health(server_name)
3. calculate_refund(order_id)
4. external_search(query)

## Human-in-the-Loop

Refunds greater than $100 require approval via /approve.

## Setup

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Swagger UI:

http://localhost:8000/docs

## Project Structure

```text
agentic-ops-assistant/
├── api/
├── data/
├── graph/
├── tools/
├── security/
├── memory.py
├── config.py
├── main.py
└── requirements.txt
```

## Hackathon Requirements Coverage

- FastAPI ✅
- LangGraph ✅
- JWT ✅
- Human-in-the-Loop ✅
- MCP Integration ✅
- Session Memory ✅
- Role-Based Approval ✅
- 
## Please find the demo video link here
https://drive.google.com/file/d/1cm4WfXhCWYz5cF8Hwnq2nmiezgTeDrjF/view?usp=drive_link
