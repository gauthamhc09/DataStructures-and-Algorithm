class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node

    def binary_to_decimal(self):
        decimal_value = 0
        if self.head is None:
            return decimal_value
        current = self.head
        current = self.head
        while current:
            decimal_value = decimal_value * 2 + current.value
            current = current.next
        return decimal_value

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

# 1 -> 1 -> 0   (binary 110)
my_linked_list = LinkedList(1)
my_linked_list.append(1)
my_linked_list.append(0)

print( my_linked_list.binary_to_decimal() )


# 1 -> 1 -> 0 -> 1   (binary 1101)
my_linked_list = LinkedList(1)
my_linked_list.append(1)
my_linked_list.append(0)
my_linked_list.append(1)

print( my_linked_list.binary_to_decimal() )



"""
    EXPECTED OUTPUT:
    ----------------
    6
    13

"""
