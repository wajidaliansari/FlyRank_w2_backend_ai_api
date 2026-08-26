from fastapi import FastAPI, HTTPException

app = FastAPI()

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
    # Loop through our list to find the matching ID
    for task in tasks_db:
        if task["id"] == task_id:
            return task
            
    # If the loop finishes and finds nothing, throw a 404 error
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")