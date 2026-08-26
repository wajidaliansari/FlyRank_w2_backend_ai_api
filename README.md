# FlyRank W2 - Task CRUD API (Backend AI Engineering)

A lightweight, full-CRUD to-do list API built using **Python**, **FastAPI**, and an in-memory data store.

---

## How to Run

1. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn
## Start the server:
uvicorn main:app --reload
## Test via Swagger UI:
Open http://localhost:8000/docs in your browser.

## Endpoints

EndpointsMethodPathDescriptionStatus CodesGET/API metadata and version200GET/healthServer health check200GET/tasksList all tasks200GET/tasks/{task_id}Get a single task by ID200, 404POST/tasksCreate a new task201, 400PUT/tasks/{task_id}Update an existing task200, 400, 404DELETE/tasks/{task_id}Remove a task204, 404

## Output
curl -i http://localhost:8000/health

## HTTP
HTTP/1.1 200 OK
date: Wed, 26 Aug 2026 09:45:19 GMT
server: uvicorn
content-length: 15
content-type: application/json
{"status":"ok"}

## Stage 7: AI vs Me
 ### Full Prompt Used
"Act as a backend developer. I need you to build a single-file CRUD API using Python and FastAPI. Instead of a real database, use an in-memory Python list pre-filled with 3 example tasks. Each task needs an id, title, and done status. Please create these 5 endpoints: GET /, GET /tasks, GET /tasks/{id}, POST /tasks, PUT /tasks/{id}, DELETE /tasks/{id}. Business Rules: If someone tries to GET, PUT, or DELETE an ID that does not exist, return a 404 error. If someone tries to POST or PUT a task, validate that the title is not empty. If it is invalid, return a 400 error. When a task is successfully created, return a 201 status code."


### Next Step: Push to GitHub

Once you save the file in VS Code, run these commands in your terminal:

```bash
git add README.md
git commit -m "docs: finalize README with Swagger screenshot and AI rematch"
git push origin main![Uploading Screenshot 2026-08-26 150654.png…]()

