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
        prev = self.head
        while (temp.next):
            prev = temp
            temp = temp.next
        self.tail = prev
        self.tail.next = None
        self.length -= 1
        if self.length == 0:
            self.head = None
            self.tail = None
            self.length = 0
        return temp
        


my_linked_list = LinkedList(1)
my_linked_list.append(2)
my_linked_list.append(3)

print('Popped:', my_linked_list.pop().value)
print('Tail:', my_linked_list.tail.value)
print('Length:', my_linked_list.length)
my_linked_list.print_list()

my_linked_list.pop()
print('Popped:', my_linked_list.pop().value)
print('Head:', my_linked_list.head)
print('Tail:', my_linked_list.tail)
print('Pop on empty list:', my_linked_list.pop())



"""
    EXPECTED OUTPUT:
    ----------------
    Popped: 3
    Tail: 2
    Length: 2
    1 -> 2
    Popped: 1
    Head: None
    Tail: None
    Pop on empty list: None

"""
