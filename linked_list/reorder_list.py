class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.length = 1

    def reorder_list(self):
        """Reorder the list: first, last, second, second to last, and so on."""
        if self.head is None or self.head.next is None:
            return
        slow = self.head
        fast = self.head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None
        
        prev = None
        curr = second
        
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
            
        first = self.head
        second = prev
        
        while second:
            temp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = temp1
            first = temp1
            second = temp2
        
        

    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.length += 1

    def print_list(self):
        values = []
        temp = self.head

        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next

        print(" -> ".join(values) if values else "empty list")

my_list = LinkedList(1)
my_list.append(2)
my_list.append(3)
my_list.append(4)
my_list.append(5)
print("Before:", end=" ")
my_list.print_list()
my_list.reorder_list()
print("After: ", end=" ")
my_list.print_list()

even_list = LinkedList(1)
even_list.append(2)
even_list.append(3)
even_list.append(4)
print("Before:", end=" ")
even_list.print_list()
even_list.reorder_list()
print("After: ", end=" ")
even_list.print_list()



"""
    EXPECTED OUTPUT:
    ----------------
    Before: 1 -> 2 -> 3 -> 4 -> 5
    After:  1 -> 5 -> 2 -> 4 -> 3
    Before: 1 -> 2 -> 3 -> 4
    After:  1 -> 4 -> 2 -> 3

"""
