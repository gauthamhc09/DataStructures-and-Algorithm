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

    def has_loop(self):
            """Return True if the list has a loop, and False if it does not."""
            tempHead = self.head
            slow = self.head
            fast = self.head
            if tempHead is None:
                return False
            while fast and fast.next:
                slow = slow.next
                fast = fast.next.next
                if slow == fast and slow == tempHead.next:
                    return True
            return False
                
                
            
# A loop: 1 -> 2 -> 3 -> 4, and 4 points back to 2
loop_list = LinkedList(1)
loop_list.append(2)
loop_list.append(3)
loop_list.append(4)
loop_list.tail.next = loop_list.head.next

print( loop_list.has_loop() )


# # No loop: 1 -> 2 -> 3 -> 4 -> None
# no_loop_list = LinkedList(1)
# no_loop_list.append(2)
# no_loop_list.append(3)
# no_loop_list.append(4)

# print( no_loop_list.has_loop() )



"""
    EXPECTED OUTPUT:
    ----------------
    True
    False

"""
