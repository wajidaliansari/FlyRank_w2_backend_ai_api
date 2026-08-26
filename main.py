from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

# --- Models for Validation ---
class TaskCreate(BaseModel):
    title: str

# --- Your In-Memory Database ---
tasks_db = [
    {"id": 1, "title": "Pack camera gear for Deoria trip", "done": False},
    {"id": 2, "title": "Review Python notes", "done": True},
    {"id": 3, "title": "Finish API assignment", "done": False}
]

# --- Stage 1 Endpoints ---
@app.get("/")
def read_root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health")
def health_check():
    return {"status": "ok"}

# --- Stage 2 Endpoints ---
@app.get("/tasks")
def get_tasks():
    return tasks_db

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

# --- Stage 3 Endpoints ---
@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate):
    # 1. Validate the input (check if the title is just empty spaces)
    if not task_data.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")
    
    # 2. Figure out the next available ID
    new_id = 1
    if len(tasks_db) > 0:
        new_id = max(task["id"] for task in tasks_db) + 1
        
    # 3. Create the new task dictionary
    new_task = {
        "id": new_id,
        "title": task_data.title,
        "done": False
    }
    
    # 4. Add it to our "database" and return it
    tasks_db.append(new_task)
    return new_task