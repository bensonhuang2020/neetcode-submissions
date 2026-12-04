class MinStack:
    # fairly straightforward, but essentially, we keep track of the current min for each value we push on. if our new value is less than the current min, it is now the current min onwards. it operates as a stack so when that's gone, the next value will have the new min.

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val, val))
            return
        self.stack.append((val, min(self.stack[-1][1], val)))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
