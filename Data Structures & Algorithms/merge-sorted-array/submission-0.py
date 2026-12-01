class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # calculate the end of the array, then the ends of both nums1 and nums2. if the end of nums1 is greater than the end of nums2, it means that it occupies the current last slot. otherwise, it's the other way around. move forward for each move. if m is done, it means that we're done since it's just the remainder of the array. however, if there's still n, we have to fill it in with the remainder since we've already exhausted nums1.
        last = m + n - 1
        while m > 0 and n > 0:
            if nums1[m - 1] > nums2[n - 1]:
                nums1[last] = nums1[m - 1]
                m -= 1
            else:
                nums1[last] = nums2[n - 1]
                n -= 1
            last -= 1
        
        while n > 0:
            nums1[last] = nums2[n - 1]
            n -= 1
            last -= 1
        

