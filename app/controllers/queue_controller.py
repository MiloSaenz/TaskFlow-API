from fastapi import APIRouter, HTTPException
from app.services.queue_service import QueueService

router = APIRouter()

service = QueueService()


@router.post("/queue", status_code=201)
def enqueue(body: dict):

    if "task" not in body:

        raise HTTPException(400, "task required")

    return service.enqueue_task(body["task"])


@router.get("/queue/next", status_code=200)
def peek():

    try:

        return service.peek_task()

    except Exception as e:

        raise HTTPException(404, "Queue empty")


@router.delete("/queue", status_code=200)
def dequeue():

    try:

        return service.dequeue_task()

    except Exception as e:

        raise HTTPException(404, "Queue empty")