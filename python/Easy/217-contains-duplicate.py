"""LeetCode 217: Contains Duplicate | Easy | Hash set

Return True if any value occurs at least twice.

A set keeps one copy of each distinct value. If the set is shorter
than the list, at least one number appeared more than once.
For [5, 2, 5], the list has three entries but the set {2, 5} has two,
so return True. For [5, 2, 7], both sizes are three, so return False.

Time: O(n) on average to build the set. Extra space: O(n) if all
values differ. This version always builds the entire set; a seen-set
loop could return as soon as it encounters a repeated value.
"""

class Solution(object):
    def containsDuplicate(self, nums):
        # Compare the number of distinct values with the input length.
        return len(set(nums)) != len(nums)
