from app.repositories.queue_repository import QueueRepository


class QueueService:

    def __init__(self):

        self.repo = QueueRepository()


    def enqueue_task(self, task):

        self.repo.enqueue(task)

        return task


    def dequeue_task(self):

        task = self.repo.dequeue()

        if task is None:

            raise Exception("Queue empty")

        return task


    def peek_task(self):

        task = self.repo.peek()

        if task is None:

            raise Exception("Queue empty")

        return task