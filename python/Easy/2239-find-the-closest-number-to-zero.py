# LeetCode 2239: Find Closest Number to Zero
# Distance to zero is abs(value), so -2 and 2 both have distance 2.
# On [-2, 2, 4], the strict '<' keeps -2 during the scan; the final
# membership check finds +2 and returns it, as the problem requires.
# The final membership check is at most one extra scan: O(n) time total.
# Extra space: O(1).

class Solution(object):
    def findClosestNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # Initialize 'closest' with the first element of the list.
        # This will store the number that is currently closest to zero.
        closest = nums[0]

        # Loop through each number in the list
        for i in nums:
            # Compare absolute values to check which number is closer to zero
            # If the current number is closer than the stored 'closest',
            # update 'closest'
            if abs(i) < abs(closest):
                closest = i

        # After the loop, 'closest' holds the number with the smallest absolute value
        # However, if 'closest' is negative and its positive counterpart exists in nums,
        # return the positive value (tie-breaking rule)
        if closest < 0 and abs(closest) in nums:
            return abs(closest)

        # Otherwise, return the closest number found
        return closest
