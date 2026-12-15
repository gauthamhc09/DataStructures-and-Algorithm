class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node


    def append(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        return True


    def find_middle_node(self):
        if self.head == 0:
            return None
        slow = self.head
        fast = self.head
        temp = slow.next
        while(fast.next):
            slow = slow.next
            temp = slow.next
            fast = temp.next
        return slow
        
        




# Odd number of nodes: 1 -> 2 -> 3 -> 4 -> 5
odd_list = LinkedList(1)
odd_list.append(2)
odd_list.append(3)
odd_list.append(4)
odd_list.append(5)

print( odd_list.find_middle_node().value )


# Even number of nodes: 1 -> 2 -> 3 -> 4 -> 5 -> 6
even_list = LinkedList(1)
even_list.append(2)
even_list.append(3)
even_list.append(4)
even_list.append(5)
even_list.append(6)

print( even_list.find_middle_node().value )



"""
    EXPECTED OUTPUT:
    ----------------
    3
    4

"""
