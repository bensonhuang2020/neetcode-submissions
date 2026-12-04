class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # the worst absolute way is to concatenate the 2 arrays and then sort and find the median lol
        # added_sorted = sorted(nums1 + nums2)
        # mid = len(added_sorted) // 2
        # if len(added_sorted) % 2:
        #     return added_sorted[mid]
        # return (added_sorted[mid] + added_sorted[mid - 1]) / 2

        # knowing that they're both sorted, instead we can just find the median by manually going through the lists
        m, n = len(nums1), len(nums2)
        i = j = 0
        median_1 = median_2 = 0
        for count in range((m + n) // 2 + 1):
            median_2 = median_1
            if i < m and j < n:
                if nums1[i] < nums2[j]:
                    median_1 = nums1[i]
                    i += 1
                else:
                    median_1 = nums2[j]
                    j += 1
            elif i >= m:
                median_1 = nums2[j]
                j += 1
            else:
                median_1 = nums1[i]
                i += 1
            
        if (m + n) % 2:
            return median_1
        return (median_1 + median_2) / 2
