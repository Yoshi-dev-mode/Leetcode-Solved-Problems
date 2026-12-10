# LeetCode 1480: Running Sum of 1d Array | Prefix sum
# At index i, save the sum of all original elements from index 0 to i.
# container holds the total so far. Read nums[i] before replacing it;
# positions after i still contain their original values.
# Trace: [3, -2, 4] gives totals 3, 1, 5, so the list becomes [3, 1, 5].
# A one-element list stays the same. The caller's list is modified.
# Time: O(n) for one pass. Extra space: O(1), reusing the input list.

class Solution:
    def runningSum(self, nums):
        container = 0
        for i in range(len(nums)):
            container += nums[i]
            nums[i] = container
        return nums
