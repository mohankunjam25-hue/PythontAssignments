from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()


# 1. Custom exception
class TaskNotFound(Exception):
    def __init__(self, task_id: int):
        self.task_id = task_id


# 2. One handler decides the response
@app.exception_handler(TaskNotFound)
async def task_not_found_handler(
    request: Request,
    exc: TaskNotFound
):
    return JSONResponse(
        status_code=404,
        content={
            "error": "Task not found",
            "task_id": exc.task_id
        }
    )


tasks = [
    {"id": 1, "title": "Learn Python"},
    {"id": 2, "title": "Learn FastAPI"}
]


# 3. Function raises the custom exception
def find_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise TaskNotFound(task_id)


# 4. Endpoint uses the helper
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    return find_task(task_id)
