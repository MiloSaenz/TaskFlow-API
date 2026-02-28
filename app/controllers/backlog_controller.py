from fastapi import APIRouter, HTTPException
from app.services.backlog_service import BacklogService

router = APIRouter()

service = BacklogService()


@router.post("/backlog/tasks", status_code=201)
def create_task(body: dict):

    if "title" not in body:

        raise HTTPException(400, "title is required")

    return service.create_task(body["title"])


@router.get("/backlog/tasks", status_code=200)
def get_tasks():

    return service.get_all_tasks()


@router.get("/backlog/tasks/{task_id}", status_code=200)
def get_task(task_id: str):

    try:

        return service.get_task(task_id)

    except Exception as e:

        raise HTTPException(404, "Task not found")


@router.delete("/backlog/tasks/{task_id}", status_code=204)
def delete_task(task_id: str):

    try:

        service.delete_task(task_id)

    except Exception as e:

        raise HTTPException(404, "Task not found")