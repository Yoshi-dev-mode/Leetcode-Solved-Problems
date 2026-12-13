# LeetCode 219: Contains Duplicate II | Sliding window + dictionary
# Before checking index i, keep only earlier values from indices max(0, i-k)
# through i-1. Drop index i-k-1 if it exists; it is too far away.
# For [1, 2, 1] and k=2, index 0 stays in the window at i=2, so return True.
# With k=1, index 0 has already been removed at i=2, so return False.
# The lookup happens before insertion. A repeated value would already have
# ended the loop, so live entries are unique and removal by value is safe.
# Time: O(n) on average. Extra space: O(min(n, k+1)), including the new value.

class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]   # Input array of integers
        :type k: int            # Maximum allowed index distance
        :rtype: bool            # True if nearby duplicate exists
        """

        m = {}  # Dictionary to store numbers currently inside the sliding window
                # Format: {number: index}

        # Loop through the array with index and value
        for i, v in enumerate(nums):

            # If window size exceeds k, remove the element
            # that is k+1 positions behind the current index
            if i > k:
                del m[nums[i - k - 1]]

            # If current value already exists in the window,
            # we found a duplicate within distance k
            if nums[i] in m:
                return True

            # Add the current value and its index to the window
            m[v] = i

        # If no nearby duplicate was found
        return False
