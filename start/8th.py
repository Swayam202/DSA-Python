class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
def traversAndPrint(head):
    currentNode = head
    while currentNode:
        print(currentNode.data, end=" -> ")
        currentNode = currentNode.next
    print("null")

node1 = Node(7)
node2 = Node(12)
node3 = Node(75)
node4 = Node(77)
node5 = Node(47)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

traversAndPrint(node1)