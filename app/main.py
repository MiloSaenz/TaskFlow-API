from fastapi import FastAPI

from app.controllers.backlog_controller import router as backlog_router
from app.controllers.undo_controller import router as undo_router
from app.controllers.queue_controller import router as queue_router

app = FastAPI(
    title="TaskFlow API",
    description="API REST con Lista Enlazada, Pila y Cola en memoria",
    version="1.0"
)

app.include_router(backlog_router)
app.include_router(undo_router)
app.include_router(queue_router)