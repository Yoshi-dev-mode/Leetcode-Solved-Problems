"""LeetCode 1. Two Sum | Easy

Return two different zero-based indices whose values add up to target.

The dictionary maps each earlier value to its index. At each index, ask:
"Have I already seen target minus the current value?" Check first, then
insert the current value, so a number can never pair with itself.

Trace: nums = [3, 2, 4], target = 6.
  Index 0: need 3; nothing is stored yet, so store 3 -> 0.
  Index 1: need 4; not found, so store 2 -> 1.
  Index 2: need 2; found at index 1, so return [1, 2].
With [3, 3] and target 6, the second 3 finds the first.

Time: O(n) on average. Extra space: O(n) for the dictionary.
"""

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]      # List of integers
        :type target: int          # Target sum
        :rtype: List[int]          # Indices of the two numbers
        """

        map = {}  # Dictionary to store numbers we have seen so far
                  # Format: {number : index}

        # Loop through the list with both index and value
        for index, value in enumerate(nums):

            # Compute the number needed to reach the target
            desire = target - value

            # Look up the partner before storing this value.
            if desire in map:
                # If found, return the index of the desired number
                # and the current index
                return [map[desire], index]

            # Store the current number and its index for future checks
            map[value] = index
