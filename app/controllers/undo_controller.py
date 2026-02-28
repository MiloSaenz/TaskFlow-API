from fastapi import APIRouter, HTTPException
from app.services.undo_service import UndoService

router = APIRouter()

service = UndoService()


@router.post("/undo", status_code=201)
def push_action(body: dict):

    if "description" not in body:

        raise HTTPException(400, "description required")

    return service.push_action(body["description"])


@router.get("/undo/peek", status_code=200)
def peek_action():

    try:

        return service.peek_action()

    except Exception as e:

        raise HTTPException(404, "Stack empty")


@router.delete("/undo", status_code=200)
def pop_action():

    try:

        return service.pop_action()

    except Exception as e:

        raise HTTPException(404, "Stack empty")