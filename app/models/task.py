from pydantic import BaseModel
from datetime import datetime
import uuid


class Task(BaseModel):

    id: str
    title: str
    createdAt: datetime

    @staticmethod
    def create(title: str):

        return Task(
            id=str(uuid.uuid4()),
            title=title,
            createdAt=datetime.now()
        )