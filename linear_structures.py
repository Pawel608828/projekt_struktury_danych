from structures import SinglyLinkedList

class QueueFIFO:
    def __init__(self):
        self._list = SinglyLinkedList()

    def enqueue(self, value):
        self._list.add_at_end(value)

    def dequeue(self):
        return self._list.remove_from_beginning()

    def peek(self):
        if self._list.head is None:
            return None
        return self._list.head.value

    def to_list(self):
        return self._list.to_list()

    def count_elements(self):
        return self._list.count_elements()


class StackLIFO:
    def __init__(self):
        self._list = SinglyLinkedList()

    def push(self, value):
        self._list.add_at_beginning(value)

    def pop(self):
        return self._list.remove_from_beginning()

    def to_list(self):
        return self._list.to_list()

    def count_elements(self):
        return self._list.count_elements()
