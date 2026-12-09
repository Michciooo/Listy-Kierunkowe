class Node:
    def __init__(self,value):
        self.value = value
        self.next_node = None
        self.previous_node = None
class SinglyLinkedList:
    def __init__(self):
        self.head : Node | None = None
        self.tail : Node | None = None
        self.size = 0
    def add_at_beginning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head
        self.head = new_node
        self.size+=1
    def add_at_end(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self.size+=1
    def remove_at_beginning(self):
        if self.head is None:
            return
        if self.head==self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next_node
        self.size-=1
    def remove_at_end(self):
        if self.tail is None:
            return
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            current = self.head
            while current.next_node !=self.tail:
                current = current.next_node
            current.next_node = None
            self.tail = current
        self.size-=1
    def count_elements(self):
        return self.size
    def find(self,value):
        current = self.head
        while current.value == value:
            if current.value == value:
                return True
            current = current.next_node
        return False
    def display(self):
        current = self.head
        if current is None:
            print("None")
            return
        while current!=self.tail:
            print(current.value,end="->")
            current = current.next_node
        print(current.value)

class DoublyLinkedList(SinglyLinkedList):
    def __init__(self):
        super().__init__()
    def add_at_beginning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head
        self.head = new_node
        self.size+=1
    def display(self):
        current = self.head
        if current is None:
            print("None")
            return
        while current!=self.tail:
            print(current.value,end="<->")
            current = current.next_node
        print(current.value)
class CircularSinglyLinkedList(SinglyLinkedList):
    def __init__(self):
        super().__init__()
class CircularDoublyLinkedList(DoublyLinkedList):
    def __init__(self):
        super().__init__()
class QueueFIFO(SinglyLinkedList):
    def __init__(self):
        super().__init__()
class StackLIFO(SinglyLinkedList):
    def __init__(self):
        super().__init__()