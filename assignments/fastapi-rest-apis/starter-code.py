from typing import Dict, List, Literal

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI(title="FastAPI Tasks API")


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    description: str = ""
    status: Literal["pending", "in-progress", "done"] = "pending"


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = None
    status: Literal["pending", "in-progress", "done"] | None = None


class Task(TaskCreate):
    id: int


tasks: Dict[int, Task] = {}
next_id = 1


@app.get("/")
def healthcheck() -> Dict[str, str]:
    return {"message": "FastAPI Tasks API is running"}


@app.get("/tasks", response_model=List[Task])
def list_tasks(status: str | None = Query(default=None)) -> List[Task]:
    if status is None:
        return list(tasks.values())
    return [task for task in tasks.values() if task.status == status]


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    task = tasks.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskCreate) -> Task:
    global next_id
    task = Task(id=next_id, **payload.model_dump())
    tasks[next_id] = task
    next_id += 1
    return task


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskUpdate) -> Task:
    task = tasks.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    updated = task.model_copy(update=payload.model_dump(exclude_none=True))
    tasks[task_id] = updated
    return updated


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int) -> Dict[str, str]:
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    del tasks[task_id]
    return {"message": "Task deleted"}


# Examples for quick testing:
# POST /tasks with JSON body:
# {
#   "title": "Create API endpoint",
#   "description": "Implement POST /tasks",
#   "status": "pending"
# }
