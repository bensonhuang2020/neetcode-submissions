class Solution:
    def maxLength(self, arr: List[str]) -> int:
        # just backtrack and see if the len of the list is equal to the len of the set. try every combination of the list. use the list and join the string, then compare length of the string and the length of the set of the string, matching means they're unique so we can find the res.
        res = 0
        n = len(arr)

        def backtrack(idx, curr):
            nonlocal res
            joined = ''.join(curr)
            if len(joined) == len(set(joined)):
                res = max(res, len(joined))
            else:
                return
            
            for i in range(idx, n):
                curr.append(arr[i])
                backtrack(i + 1, curr)
                curr.pop()
            return
        
        for j in range(n):
            backtrack(j + 1, [arr[j]])

        return res
