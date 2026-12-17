class Stack:
    def __init__(self):
        self.stack = []

    def empty(self):
        return len(self.stack) == 0

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if not self.empty():
            return self.stack.pop()
        return None

    def top(self):
        if not self.empty():
            return self.stack[-1]
        return None

    def size(self):
        return len(self.stack)
