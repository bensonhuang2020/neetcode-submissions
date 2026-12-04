class Solution:
    def compress(self, chars: List[str]) -> int:
        # here, k acts not only as the result but the pointer for where the next valeu goes. our left to right tracks which subarray we're looking at. every time there's a mismatch, k is equal to l, then we go forward. if the length of r - l is greater than 1, that means that there's a number we'll need to put. we can just append in place so it's fine, but we'll convert the difference to string, and replace for the k chars, just add 1 every time. the end is for if hte last subarray ends without a different char, so we'll have to compress that too.
        if len(chars) == 1:
            return 1

        k = l = 0
        for r in range(len(chars)):
            if chars[l] != chars[r]:
                chars[k] = chars[l]
                k += 1
                if r - l > 1:
                    count = str(r - l)
                    for c in count:
                        chars[k] = c
                        k += 1
                l = r

        chars[k] = chars[l]
        k += 1
        if l != r:
            count = str(r - l + 1)
            for c in count:
                chars[k] = c
                k += 1
        return k