# LeetCode 1768: Merge Strings Alternately
# At index i, append from word1 first and then word2, if each has a character.
# Example: 'ab' and 'XYZ' produce 'aXbYZ': at i=2, only word2 has a character.
# The loop uses OR so it keeps going after the shorter string runs out.
# Time: O(m + n). Extra space: O(m + n) for the list before joining.

class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        Merges two strings by alternating their characters.
        If one string is longer, the remaining characters
        are appended at the end.
        """
        
        s = []          # List to store merged characters
        i = 0           # Index for both strings

        # Continue while there are still characters in either string
        while i < len(word1) or i < len(word2):
            
            # Add character from word1 if index is valid
            if i < len(word1):
                s.append(word1[i])
            
            # Add character from word2 if index is valid
            if i < len(word2):
                s.append(word2[i])
            
            i += 1       # Move to the next index

        # Join list into a single string and return
        return ''.join(s)
