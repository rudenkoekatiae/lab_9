class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class Stack:
    def __init__(self):
        self.head = None
        self.size = 0

    def push(self, item):
        self.head = Node(item, self.head)
        self.size += 1

    def pop(self):
        val = self.head.val
        self.head = self.head.next
        self.size -= 1
        return val

    def peek(self):
        return self.head.val

    def is_empty(self):
        return self.head is None

    def __len__(self):
        return self.size


class MyQueue:
    def __init__(self):
        self.inbox = Stack()
        self.outbox = Stack()

    def push(self, x: int) -> None:
        self.inbox.push(x)

    def _transfer(self):
        if self.outbox.is_empty():
            while not self.inbox.is_empty():
                self.outbox.push(self.inbox.pop())

    def pop(self) -> int:
        self._transfer()
        return self.outbox.pop()

    def peek(self) -> int:
        self._transfer()
        return self.outbox.peek()

    def empty(self) -> bool:
        return self.inbox.is_empty() and self.outbox.is_empty()