from pydantic import BaseModel
from datetime import datetime


class Action(BaseModel):

    description: str
    createdAt: datetime