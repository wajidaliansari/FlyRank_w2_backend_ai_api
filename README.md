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


<img width="901" height="688" alt="Screenshot 2026-08-26 153550" src="https://github.com/user-attachments/assets/b3841363-49f7-4e53-a347-17e0e86a35b6" />
<img width="1466" height="178" alt="Screenshot 2026-08-26 151541" src="https://github.com/user-attachments/assets/7360d11a-c5da-458e-b505-fa75b3d7ad65" />
<img width="1816" height="930" alt="Screenshot 2026-08-26 151325" src="https://github.com/user-attachments/assets/18518e92-c788-453d-bb6e-5b9d866f33fb" />
<img width="887" height="792" alt="Screenshot 2026-08-26 150722" src="https://github.com/user-attachments/assets/950fae3e-fa71-41c4-a0e1-2fb0478d09ae" />
<img width="900" height="905" alt="Screenshot 2026-08-26 150629" src="https://github.com/user-attachments/assets/f3b498e1-701a-4656-a56d-af3f92e3b530" />
<img width="887" height="772" alt="Screenshot 2026-08-26 150527" src="https://github.com/user-attachments/assets/fcd05c44-ec4c-4f72-ab8a-0716d132e863" />
<img width="886" height="767" alt="Screenshot 2026-08-26 150457" src="https://github.com/user-attachments/assets/f25857e6-94ec-4ef4-a667-b8ab2e5e57e1" />
<img width="887" height="782" alt="Screenshot 2026-08-26 150425" src="https://github.com/user-attachments/assets/63d8d131-fb12-423b-b3af-1a4ce4055590" />
<img width="891" height="917" alt="Screenshot 2026-08-26 150411" src="https://github.com/user-attachments/assets/5a4fd959-af94-436e-b098-e0f4a0c50997" />
<img width="891" height="912" alt="Screenshot 2026-08-26 150142" src="https://github.com/user-attachments/assets/4ba2331b-2a84-460d-a474-9acabc9e01f3" />
<img width="956" height="867" alt="Screenshot 2026-08-26 150048" src="https://github.com/user-attachments/assets/caced1c1-5052-4bf2-8325-4ef74e9936c9" />
<img width="973" height="392" alt="Screenshot 2026-08-26 144646" src="https://github.com/user-attachments/assets/9024b6e9-ffaf-4641-8d94-4ecaca0d6601" />
<img width="1868" height="827" alt="Screenshot 2026-08-26 144614" src="https://github.com/user-attachments/assets/9250c70d-ba69-4537-806e-789ee7c5f99d" />
<img width="972" height="341" alt="Screenshot 2026-08-26 144014" src="https://github.com/user-attachments/assets/19c09619-b550-42f6-99ac-c117e69aa903" />
<img width="971" height="298" alt="Screenshot 2026-08-26 143947" src="https://github.com/user-attachments/assets/0d88810e-032a-4f7b-aff5-d3555aa05e2b" />
<img width="970" height="377" alt="Screenshot 2026-08-26 143916" src="https://github.com/user-attachments/assets/5cd614be-78a5-444d-af10-184560855563" />
<img width="970" height="307" alt="Screenshot 2026-08-26 143650" src="https://github.com/user-attachments/assets/e8d82aa8-edc6-47c6-ba01-b4f43cd99234" />
<img width="970" height="375" alt="Screenshot 2026-08-26 143629" src="https://github.com/user-attachments/assets/e084e701-c8ef-437c-9e85-4cd873ac8cab" />
