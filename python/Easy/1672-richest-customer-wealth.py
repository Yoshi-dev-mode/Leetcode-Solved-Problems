class Solution(object):
    def maximumWealth(self, accounts):
        # Sum each customer's row in place, sort the resulting totals,
        # and return the largest total at the last position.
        # Example: [[1, 2], [4, 0]] becomes [3, 4], so return 4.
        # The original rows are replaced, so callers lose that breakdown.
        # For m customers and n entries per customer, time is
        # O(m*n + m*log m): summing visits all entries, then sorting
        # orders m totals. CPython's in-place sort can use O(m) extra space.
        # A running maximum could avoid sorting and preserve the input.

        for i in range(len(accounts)):
            accounts[i] = sum(accounts[i])  # fixed inner sum

        accounts.sort()
        return accounts[-1]

