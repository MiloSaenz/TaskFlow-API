class Node:

    def __init__(self, data):

        self.data = data
        self.next = None


class LinkedListRepository:

    def __init__(self):

        self.head = None


    def insert(self, task):

        new_node = Node(task)

        if self.head is None:

            self.head = new_node
            return

        current = self.head

        while current.next:

            current = current.next

        current.next = new_node


    def get_all(self):

        tasks = []

        current = self.head

        while current:

            tasks.append(current.data)
            current = current.next

        return tasks


    def find_by_id(self, task_id):

        current = self.head

        while current:

            if current.data.id == task_id:

                return current.data

            current = current.next

        return None


    def delete(self, task_id):

        current = self.head
        previous = None

        while current:

            if current.data.id == task_id:

                if previous is None:

                    self.head = current.next

                else:

                    previous.next = current.next

                return True

            previous = current
            current = current.next

        return False