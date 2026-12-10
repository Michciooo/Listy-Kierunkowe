class Node:
    def __init__(self,value):
        self.value : int = value
        self.next_node : Node | None = None
        self.previous_node : Node | None = None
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
    def find(self, value):
        current = self.head
        while current is not None:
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
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.head = new_node
        self.size += 1
    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            new_node.previous_node = self.tail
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
            self.head.previous_node = None
        self.size-=1
    def remove_at_end(self):
        if self.tail is None:
            return
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = None
        self.size-=1
class CircularSinglyLinkedList(SinglyLinkedList):
    def __init__(self):
        super().__init__()
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node

        self.tail.next_node = self.head
        self.size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node

        self.tail.next_node = self.head
        self.size += 1
    def remove_at_beginning(self):
        if self.head is None:
            return
        if self.head==self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next_node
            self.tail.next_node = self.head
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
            current.next_node = self.head
            self.tail = current
        self.size-=1
    def display(self):
        result = []
        if self.head is None:
            return result
        current = self.head
        while True:
            result.append(current.value)
            current = current.next_node
            if current == self.head:
                break
        return result
class CircularDoublyLinkedList(DoublyLinkedList):
    def __init__(self):
        super().__init__()
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            new_node.previous_node = self.tail

            self.head.previous_node = new_node
            self.tail.next_node = new_node
            self.head = new_node
        self.size += 1
    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.previous_node = self.tail
            new_node.next_node = self.head
            self.tail.next_node = new_node
            self.head.previous_node = new_node
            self.tail = new_node
        self.size += 1
    def remove_at_beginning(self):
        if self.head is None:
            return
        if self.head==self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next_node
            self.head.previous_node = self.tail
        self.size-=1
    def remove_at_end(self):
        if self.tail is None:
            return
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = self.head
        self.size-=1
    def display(self):
        result = []
        if self.head is None:
            return result
        current = self.head
        while True:
            result.append(current.value)
            current = current.next_node
            if current == self.head:
                break
class QueueFIFO(SinglyLinkedList):
    def __init__(self):
        self.list = SinglyLinkedList()
    def enqueue(self,value):
        new_node = Node(value)
        if self.list.head is None:
            self.list.head = new_node
        else:
            self.list.tail.next_node = new_node
        self.list.tail = new_node
        self.list.size+=1
    def dequeue(self):
        if self.list.head is None:
            return
        if self.list.head==self.list.tail:
            self.list.head = self.list.tail = None
        else:
            self.list.head = self.list.head.next_node
        self.list.size-=1
    def count_elements(self):
        return self.list.size
    def find(self,value):
        current = self.list.head
        while current.value == value:
            if current.value == value:
                return True
            current = current.next_node
        return False
    def display(self):
        current = self.list.head
        if current is None:
            print("None")
            return
        while current!=self.list.tail:
            print(current.value,end="->")
            current = current.next_node
        print(current.value)
class StackLIFO(SinglyLinkedList):
    def __init__(self):
        self.list = SinglyLinkedList()
    def push(self,value):
        new_node = Node(value)
        if self.list.head is None:
            self.list.head = new_node
        else:
            self.list.tail.next_node = new_node
        self.list.tail = new_node
        self.list.size+=1
    def pop(self):
        if self.list.tail is None:
            return
        if self.list.head == self.list.tail:
            self.list.head = self.list.tail = None
        else:
            current = self.list.head
            while current.next_node !=self.list.tail:
                current = current.next_node
            current.next_node = None
            self.list.tail = current
        self.list.size-=1
    def count_elements(self):
        return self.list.size
    def find(self,value):
        current = self.list.head
        while current.value == value:
            if current.value == value:
                return True
            current = current.next_node
        return False
    def display(self):
        current = self.list.head
        if current is None:
            print("None")
            return
        while current!=self.list.tail:
            print(current.value,end="->")
            current = current.next_node
        print(current.value)