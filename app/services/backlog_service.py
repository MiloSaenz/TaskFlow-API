from app.repositories.linked_list_repository import LinkedListRepository
from app.models.task import Task


class BacklogService:

    def __init__(self):

        self.repo = LinkedListRepository()


    def create_task(self, title):

        task = Task.create(title)

        self.repo.insert(task)

        return task


    def get_all_tasks(self):

        return self.repo.get_all()


    def get_task(self, task_id):

        task = self.repo.find_by_id(task_id)

        if task is None:

            raise Exception("Task not found")

        return task


    def delete_task(self, task_id):

        deleted = self.repo.delete(task_id)

        if not deleted:

            raise Exception("Task not found")