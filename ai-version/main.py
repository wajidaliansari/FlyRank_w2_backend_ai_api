from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Task CRUD API",
    description="A simple CRUD API using FastAPI and an in-memory list",
    version="1.0.0"
)


# -----------------------------
# Data Models
# -----------------------------

class Task(BaseModel):
    id: int
    title: str
    done: bool


class TaskCreate(BaseModel):
    title: str
    done: bool = False


# -----------------------------
# In-memory task list
# -----------------------------

tasks = [
    {"id": 1, "title": "Learn FastAPI", "done": False},
    {"id": 2, "title": "Build CRUD API", "done": False},
    {"id": 3, "title": "Deploy the project", "done": True},
]


# -----------------------------
# GET /
# -----------------------------

@app.get("/")
def home():
    return {
        "message": "Task CRUD API is running",
        "endpoints": [
            "GET /tasks",
            "GET /tasks/{id}",
            "POST /tasks",
            "PUT /tasks/{id}",
            "DELETE /tasks/{id}"
        ]
    }


# -----------------------------
# GET /tasks
# -----------------------------

@app.get("/tasks")
def get_tasks():
    return tasks


# -----------------------------
# GET /tasks/{id}
# -----------------------------

@app.get("/tasks/{id}")
def get_task(id: int):
    for task in tasks:
        if task["id"] == id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# -----------------------------
# POST /tasks
# -----------------------------

@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    # Validate title
    if not task.title.strip():
        raise HTTPException(
            status_code=400,
            detail="Title cannot be empty"
        )

    # Generate a new ID
    new_id = max([task["id"] for task in tasks], default=0) + 1

    new_task = {
        "id": new_id,
        "title": task.title,
        "done": task.done
    }

    tasks.append(new_task)

    return new_task


# -----------------------------
# PUT /tasks/{id}
# -----------------------------

@app.put("/tasks/{id}")
def update_task(id: int, task: TaskCreate):
    # Find task
    for existing_task in tasks:
        if existing_task["id"] == id:

            # Validate title
            if not task.title.strip():
                raise HTTPException(
                    status_code=400,
                    detail="Title cannot be empty"
                )

            existing_task["title"] = task.title
            existing_task["done"] = task.done

            return existing_task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# -----------------------------
# DELETE /tasks/{id}
# -----------------------------

@app.delete("/tasks/{id}")
def delete_task(id: int):
    for index, task in enumerate(tasks):
        if task["id"] == id:
            deleted_task = tasks.pop(index)

            return {
                "message": "Task deleted successfully",
                "task": deleted_task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )