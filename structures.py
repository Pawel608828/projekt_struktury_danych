class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_at_beginning(self, value):
        node = Node(value)
        node.next_node = self.head
        if self.head is not None:
            self.head.previous_node = node
        else:
            self.tail = node
        self.head = node
        self._size += 1
        self._update_links()

    def add_at_end(self, value):
        node = Node(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next_node = node
            node.previous_node = self.tail
            self.tail = node
        self._size += 1
        self._update_links()

    def remove_from_beginning(self):
        if self.head is None:
            return None
        value = self.head.value
        self.head = self.head.next_node
        self._size -= 1
        if self.head is None:
            self.tail = None
        self._update_links()
        return value

    def remove_from_end(self):
        if self.tail is None:
            return None
        value = self.tail.value
        if self._size == 1:
            self.head = self.tail = None
        else:
            current = self.head
            while current.next_node is not self.tail:
                current = current.next_node
            self.tail = current
        self._size -= 1
        self._update_links()
        return value

    def find(self, value):
        current = self.head
        for _ in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def remove_value(self, value):
        current = self.head
        for _ in range(self._size):
            if current.value == value:
                if current is self.head:
                    return self.remove_from_beginning()
                if current is self.tail:
                    return self.remove_from_end()
                previous = self.head
                while previous.next_node is not current:
                    previous = previous.next_node
                previous.next_node = current.next_node
                self._size -= 1
                self._update_links()
                return value
            current = current.next_node
        return None

    def to_list(self):
        result = []
        current = self.head
        for _ in range(self._size):
            result.append(current.value)
            current = current.next_node
        return result

    def to_list_reverse(self):
        result = []
        current = self.tail
        for _ in range(self._size):
            result.append(current.value)
            current = current.previous_node
        return result

    def count_elements(self):
        return self._size

    def display(self):
        return self.to_list()

    def _update_links(self):
        current = self.head
        previous = None
        for _ in range(self._size):
            current.previous_node = None
            if previous is not None:
                previous.next_node = current
            previous = current
            current = current.next_node
        if self.tail is not None:
            self.tail.next_node = None

class DoublyLinkedList(SinglyLinkedList):
    def _update_links(self):
        current = self.head
        previous = None
        for _ in range(self._size):
            current.previous_node = previous
            if previous is not None:
                previous.next_node = current
            previous = current
            current = current.next_node
        if self.tail is not None:
            self.tail.next_node = None

class CircularSinglyLinkedList(SinglyLinkedList):
    def _update_links(self):
        current = self.head
        previous = None
        for _ in range(self._size):
            current.previous_node = None
            if previous is not None:
                previous.next_node = current
            previous = current
            current = current.next_node
        if self.tail is not None:
            self.tail.next_node = self.head

class CircularDoublyLinkedList(DoublyLinkedList):
    def _update_links(self):
        current = self.head
        previous = None
        for _ in range(self._size):
            current.previous_node = previous
            if previous is not None:
                previous.next_node = current
            previous = current
            current = current.next_node
        if self.tail is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
