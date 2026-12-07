"""LeetCode 20. Valid Parentheses | Easy

Recognize whether every bracket closes in the right order.

Think of the stack as a pile of unfinished opening brackets. The last
opening bracket must be closed first. A closing bracket is invalid if
the pile is empty or if the bracket on top is the wrong type.

Trace: "([])" pushes "(" and "[", then "]" pops "[" and ")" pops "(".
The stack is empty at the end, so the string is valid.
In "([)]", ")" arrives while "[" is on top, so return False.

Time: O(n) for one scan. Extra space: O(n) if all brackets open.
"""

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        # Each closing bracket tells us which opening bracket to pop.
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for c in s:

            if c in pairs:
                if not stack or stack[-1] != pairs[c]:
                    return False

                stack.pop()

            else:
                stack.append(c)

        # Any opening brackets still on the stack were never closed.
        return not stack

result = Solution()
print(result.isValid(''))
