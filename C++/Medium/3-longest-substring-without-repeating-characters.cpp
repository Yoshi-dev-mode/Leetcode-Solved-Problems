
#include <iostream>
#include <unordered_map>
#include <algorithm>
#include <string>

using namespace std;

class Solution {
public:
    // Finds the length of the longest substring without repeating characters.
    int lengthOfLongestSubstring(string s) {

        // Stores each character and its most recent index.
        unordered_map<char, int> charIndex;

        // Left pointer marks the beginning of the sliding window.
        int left = 0;

        // Stores the maximum substring length found.
        int maxLength = 0;

        // Right pointer expands the sliding window.
        for (int right = 0; right < s.length(); right++) {

            char currentVal = s[right];

            // Sliding-window invariant: s[left..right-1] has all unique chars.
            // The `>= left` guard ignores stale indices from before the window:
            // on "abba", when right reaches the second 'a', left is already 2,
            // so ignoring charIndex['a'] = 0 keeps left from jumping backward.
            // Check if the current character was previously encountered
            // within the current sliding window.
            if (charIndex.count(currentVal) && charIndex[currentVal] >= left) {

                // Move the left pointer past the previous occurrence
                // to ensure that the substring has unique characters.
                left = charIndex[currentVal] + 1;
            }

            // Update the most recent index of the current character.
            charIndex[currentVal] = right;

            // Calculate the current window length and update the maximum.
            maxLength = max(maxLength, (right - left) + 1);
        }

        // Return the longest substring length without repeating characters.
        return maxLength;
    }
};

int main() {

    Solution solution;

    // Sample input.
    string letters = "pwwkew";

    // Display the length of the longest substring.
    cout << "Input: " << letters << endl;
    cout << "Output: " << solution.lengthOfLongestSubstring(letters) << endl;

    return 0;
}