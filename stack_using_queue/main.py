class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def push(self, item):
        node = Node(item)
        if self.tail:
            self.tail.next = node
        self.tail = node
        if self.head is None:
            self.head = node
        self.size += 1

    def pop(self):
        val = self.head.val
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return val

    def peek(self):
        return self.head.val

    def is_empty(self):
        return self.head is None

    def __len__(self):
        return self.size


class MyStack:
    def __init__(self):
        self.q = Queue()

    def push(self, x: int) -> None:
        self.q.push(x)
        for _ in range(len(self.q) - 1):
            self.q.push(self.q.pop())

    def pop(self) -> int:
        return self.q.pop()

    def top(self) -> int:
        return self.q.peek()

    def empty(self) -> bool:
        return self.q.is_empty()