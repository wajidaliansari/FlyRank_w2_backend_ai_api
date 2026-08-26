from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# --- Models for Validation ---
class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None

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
    if not task_data.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")
    
    new_id = 1
    if len(tasks_db) > 0:
        new_id = max(task["id"] for task in tasks_db) + 1
        
    new_task = {
        "id": new_id,
        "title": task_data.title,
        "done": False
    }
    
    tasks_db.append(new_task)
    return new_task

# --- Stage 4 Endpoints ---
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task_data: TaskUpdate):
    # Check if the user sent an empty body
    if task_data.title is None and task_data.done is None:
        raise HTTPException(status_code=400, detail="Must provide title or done status to update")
        
    # Check if the title is empty spaces
    if task_data.title is not None and not task_data.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")

    for task in tasks_db:
        if task["id"] == task_id:
            if task_data.title is not None:
                task["title"] = task_data.title
            if task_data.done is not None:
                task["done"] = task_data.done
            return task
            
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    for index, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db.pop(index)
            return
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")