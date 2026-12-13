from structures import (
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList
)
from linear_structures import QueueFIFO, StackLIFO


# Pusta struktura
lista1 = SinglyLinkedList()
assert lista1.remove_from_beginning() is None
assert lista1.remove_from_end() is None
assert lista1.find(5) is None
print("Test pustej listy: OK")


# Jeden wezel
lista2 = SinglyLinkedList()
lista2.add_at_end(7)
assert lista2.to_list() == [7]
assert lista2.remove_from_beginning() == 7
assert lista2.head is None
assert lista2.tail is None
print("Test jednego wezla: OK")


# Kilka elementow
lista3 = SinglyLinkedList()
lista3.add_at_end(4)
lista3.add_at_end(9)
lista3.add_at_end(2)
assert lista3.to_list() == [4, 9, 2]
print("Test kilku elementow: OK")


# Duplikaty
lista4 = SinglyLinkedList()
lista4.add_at_end(4)
lista4.add_at_end(9)
lista4.add_at_end(4)
lista4.add_at_end(2)
assert lista4.find(9).value == 9
assert lista4.remove_value(4) == 4
assert lista4.to_list() == [9, 4, 2]
print("Test duplikatow: OK")


# Lista dwukierunkowa
lista5 = DoublyLinkedList()
lista5.add_at_end(4)
lista5.add_at_end(9)
lista5.add_at_end(2)
assert lista5.to_list() == [4, 9, 2]
assert lista5.to_list_reverse() == [2, 9, 4]
print("Test listy dwukierunkowej: OK")


# Lista cykliczna
lista6 = CircularSinglyLinkedList()
lista6.add_at_end(4)
lista6.add_at_end(9)
lista6.add_at_end(2)
assert lista6.to_list() == [4, 9, 2]
assert lista6.find(99) is None
assert lista6.tail.next_node is lista6.head
print("Test listy cyklicznej: OK")


# Lista dwukierunkowa cykliczna
lista7 = CircularDoublyLinkedList()
lista7.add_at_end(4)
lista7.add_at_end(9)
lista7.add_at_end(2)
assert lista7.to_list() == [4, 9, 2]
assert lista7.to_list_reverse() == [2, 9, 4]
assert lista7.tail.next_node is lista7.head
assert lista7.head.previous_node is lista7.tail
print("Test listy dwukierunkowej cyklicznej: OK")


# Kolejka FIFO
kolejka = QueueFIFO()
kolejka.enqueue(4)
kolejka.enqueue(9)
kolejka.enqueue(2)
assert kolejka.dequeue() == 4
assert kolejka.dequeue() == 9
assert kolejka.dequeue() == 2
assert kolejka.dequeue() is None
print("Test kolejki FIFO: OK")


# Stos LIFO
stos = StackLIFO()
stos.push(4)
stos.push(9)
stos.push(2)
assert stos.pop() == 2
assert stos.pop() == 9
assert stos.pop() == 4
assert stos.pop() is None
print("Testu stosu LIFO: OK")


print("Wszystkie testy zakonczone.")
