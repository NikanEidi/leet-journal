class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node1.next = node2
node2.next = node3

head = node1

def rev_ll(head):
    prev = None
    current = head
    while current is not None:
        next_node = current.next  
        current.next = prev       
        prev = current            
        current = next_node
    return prev

head = rev_ll(head)

curr = head
while curr:
    print(curr.value, end=" -> ")
    curr = curr.next
print("None")
