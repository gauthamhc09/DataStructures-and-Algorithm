class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        

class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_list(self):
        values = []
        temp = self.head

        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next

        print(" -> ".join(values) if values else "empty list")
        
    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True

    def pop(self):
        if self.length == 0:
            return None
        temp = self.head
        pre = self.head
        while(temp.next):
            pre = temp
            temp = temp.next
        self.tail = pre
        self.tail.next = None
        self.length -= 1
        if self.length == 0:
            self.head = None
            self.tail = None
        return temp

    def prepend(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.length += 1
        return True

    def pop_first(self):
        if self.length == 0:
            return None
        prev = self.head
        temp = self.head.next
        self.head = temp
        prev.next = None
        self.length -= 1
        if self.length == 0:
            self.tail = None
        return prev

        




my_linked_list = LinkedList(1)
my_linked_list.append(2)
my_linked_list.append(3)

popped = my_linked_list.pop_first()
print('Popped:', popped.value)
print('Popped node next:', popped.next)
print('Head:', my_linked_list.head.value)
print('Length:', my_linked_list.length)
my_linked_list.print_list()

my_linked_list.pop_first()
print('Popped:', my_linked_list.pop_first().value)
print('Head:', my_linked_list.head)
print('Tail:', my_linked_list.tail)
print('Pop first on empty list:', my_linked_list.pop_first())



"""
    EXPECTED OUTPUT:
    ----------------
    Popped: 1
    Popped node next: None
    Head: 2
    Length: 2
    2 -> 3
    Popped: 3
    Head: None
    Tail: None
    Pop first on empty list: None

"""
