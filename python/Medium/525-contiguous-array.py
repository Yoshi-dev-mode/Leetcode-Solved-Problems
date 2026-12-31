
class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        # Prefix-sum + hash-map insight (O(n) time, O(n) space):
        # Mapping 0 -> -1 and 1 -> +1 turns "equal 0s and 1s" into "sum == 0".
        # If the running sum repeats at indices j and i, nums[j+1..i] sums to 0.
        # Seeding {0: -1} handles balanced prefixes starting at index 0, and
        # keeping only the earliest index maximizes subarray length (i - j).
        # Stores the first index where each count appears
        count_map = {0: -1}

        count = 0
        max_length = 0

        for i, num in enumerate(nums):

            # Treat 0 as -1 and 1 as +1
            if num == 0:
                count -= 1
            else:
                count += 1

            # If we've seen this count before,
            # the elements between have equal 0s and 1s
            if count in count_map:
                length = i - count_map[count]
                max_length = max(max_length, length)

            else:
                # Save only the first occurrence
                count_map[count] = i

        return max_length


# Main program for testing
if __name__ == "__main__":
    solution = Solution()

    nums = [0, 1, 0, 1, 1, 1, 0]

    print("Input:", nums)
    print("Maximum Length:", solution.findMaxLength(nums))
