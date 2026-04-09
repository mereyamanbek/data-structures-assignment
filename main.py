from collections import deque

# -------- STACK --------
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        print("Stack:", self.items)

    def clear(self):
        self.items = []


def remove_less_than_average(stack):
    avg = sum(stack.items) / len(stack.items)
    stack.items = [x for x in stack.items if x >= avg]


# -------- QUEUE --------
class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.popleft()

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        print("Queue:", list(self.items))

    def clear(self):
        self.items.clear()


def remove_even(queue):
    queue.items = deque([x for x in queue.items if x % 2 != 0])

# -------- HEAPIFY --------
def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


    # -------- LINKED LIST --------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

# -------- BINARY TREE --------
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    if root is None:
        return TreeNode(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root


def inorder(root):
    if root:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)

        # -------- TEST --------
if __name__ == "__main__":
    # STACK
    s = Stack()
    s.push(1)
    s.push(5)
    s.push(2)
    s.push(10)
    remove_less_than_average(s)
    s.display()

    # QUEUE
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    q.enqueue(4)
    remove_even(q)
    q.display()

    # HEAP
    arr = [3, 5, 1, 10, 2]
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    print("Heap:", arr)

    # LINKED LIST
    ll = LinkedList()
    ll.add_end(1)
    ll.add_end(2)
    ll.add_end(3)
    ll.display()

    # TREE
    root = None
    root = insert(root, 5)
    root = insert(root, 2)
    root = insert(root, 8)
    print("Tree:")
    inorder(root)
