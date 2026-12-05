class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        # if all 0s is in deadends, we can't start
        if "0000" in deadends:
            return -1
        
        # for each digit in the lock, attempt to turn up or down. we turn the str into int so that we can +1 and mod to go up or down, then back to string. concatenate all the rest of the values then the individual one to simulate single roll.
        def unlock(lock):
            res = []
            for i in range(4):
                digit = str((int(lock[i]) + 1) % 10)
                res.append(lock[:i] + digit + lock[i+1:])
                digit = str((int(lock[i]) - 1) % 10)
                res.append(lock[:i] + digit + lock[i+1:])
            return res
        
        # use a queue for bfs since we can only change 1 digit at a time.
        q = deque([("0000", 0)])
        visited = set(deadends)

        # we'll have 8 values per try, if any of them have already been tried, we'll just append to the queue and check if the lock is target.
        while q:
            lock, turns = q.popleft()
            if lock == target:
                return turns
            for unlocks in unlock(lock):
                if unlocks not in visited:
                    visited.add(unlocks)
                    q.append((unlocks, turns + 1))
        
        return -1