class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.previous = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def display(self):
        current = self.head
        while current:
            print(current.data, end = " -> ")
            current = current.next
        print("None")

    def insert_head(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            self.tail = self.head
            return

        new_node.next = self.head
        self.head.previous = new_node
        self.head = new_node

    def insert_tail(self, data):
        new_node = Node(data)
        if not self.tail:
            self.head = new_node
            self.tail = self.head
            return
        
        self.tail.next = new_node
        new_node.previous = self.tail
        self.tail = new_node

    
    def remove_by_index(self, index):
        if index < 0:
            return

        current = self.head
        position = 0

        while current and position < index:
            current = current.next
            position += 1

        if not current:
            return
        
        if current == self.head:
            self.head = current.next
            if self.head:
                self.head.previous = None
            else:
                self.tail = None
            return
        
        if current == self.tail:
            self.tail = current.previous
            self.tail.next = None
            return
        
        current.previous.next = current.next
        current.next.previous = current.previous
    
    def remove_duplicates(self):
        current = self.head
        seen = set()

        while current:
            next_node = current.next

            if current.data in seen:

                if current == self.head:
                    self.head = current.next
                    if self.head:
                        self.head.previous = None
                elif current == self.tail:
                    self.tail = current.previous
                    if self.tail:
                        self.tail.next = None
                else:
                    current.previous.next = current.next
                    current.next.previous = current.previous
            else:
                seen.add(current.data)

            current = next_node
    
    def search_element(self, value):
        current = self.head
        index = 0

        while current:
            if current.data == value:
                return index
            current = current.next
            index += 1

        return -1
    
    def size(self):
        current = self.head
        size = 0
        while current:
            size+=1
            current = current.next
        return size

