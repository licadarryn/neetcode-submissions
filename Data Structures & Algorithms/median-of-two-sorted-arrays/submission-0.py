class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums2) < len(nums1):
            nums1, nums2 = nums2, nums1

        A = nums1
        B = nums2

        m = len(A)
        n = len(B)

        half = (m + n + 1) // 2
        left, right = 0, m
        cut = -1

        while left <= right: 
            i = left + (right - left) // 2
            j = half - i 

            if i == 0 or j == n or A[i-1] <= B[j]:
                cut = i
                left = i + 1
            else:
                right = i - 1

        i = cut
        j = half - i

        a_left = A[i-1] if i > 0 else float('-inf')
        a_right = A[i] if i < m else float('inf')
        b_left = B[j-1] if j > 0 else float('-inf')
        b_right = B[j] if j < n else float('inf')

        if (m + n) % 2 == 0:
            return (max(a_left, b_left) + min(a_right, b_right)) / 2
        else:
            return max(a_left, b_left)