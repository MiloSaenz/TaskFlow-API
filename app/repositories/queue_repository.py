from collections import deque


class QueueRepository:

    def __init__(self):

        self.queue = deque()


    def enqueue(self, task):

        self.queue.append(task)


    def dequeue(self):

        if not self.queue:

            return None

        return self.queue.popleft()


    def peek(self):

        if not self.queue:

            return None

        return self.queue[0]