from app.repositories.stack_repository import StackRepository
from app.models.action import Action
from datetime import datetime


class UndoService:

    def __init__(self):

        self.repo = StackRepository()


    def push_action(self, description):

        action = Action(
            description=description,
            createdAt=datetime.now()
        )

        self.repo.push(action)

        return action


    def pop_action(self):

        action = self.repo.pop()

        if action is None:

            raise Exception("Stack empty")

        return action


    def peek_action(self):

        action = self.repo.peek()

        if action is None:

            raise Exception("Stack empty")

        return action