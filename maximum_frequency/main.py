from collections import deque

class FreqStack:

    def __init__(self):
        self.freq = {}
        self.levels = {}
        self.max_freq = 0

    def push(self, val: int) -> None:
        f = self.freq.get(val, 0) + 1
        self.freq[val] = f
        if f > self.max_freq:
            self.max_freq = f
        if f not in self.levels:
            self.levels[f] = deque()
        self.levels[f].append(val)

    def pop(self) -> int:
        target = self.levels[self.max_freq].pop()
        self.freq[target] -= 1
        if not self.levels[self.max_freq]:
            self.max_freq -= 1
        return target