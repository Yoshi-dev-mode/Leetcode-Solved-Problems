
/*
 * LeetCode 34: Find First and Last Position of Element in Sorted Array
 *
 * Difficulty: Medium
 * Approach: Binary Search (STL)
 * Language: C++
 *
 * On sorted input, lower_bound finds the first value >= target;
 * upper_bound finds the first value > target. Subtract begin() to get
 * the indices. All matches lie between those boundaries, so subtract
 * one from the upper boundary to get the last matching index.
 * Trace: [5, 7, 7, 8, 8, 10], target 8 -> boundaries 3 and 5 -> [3, 4].
 * For target 6, lower_bound lands on 7, which is why the equality check matters.
 *
 * Time Complexity: O(log n)
 * Space Complexity: O(1)
 */

#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

class Solution {
public:
    vector<int> searchRange(vector<int>& nums, int target) {

        // Find the first occurrence of the target.
        int first = lower_bound(nums.begin(), nums.end(), target) - nums.begin();

        // Return {-1, -1} if the target does not exist.
        if (first == nums.size() || nums[first] != target) {
            return {-1, -1};
        }

        // Find the last occurrence of the target.
        int last = upper_bound(nums.begin(), nums.end(), target) - nums.begin() - 1;

        // Return the first and last positions.
        return {first, last};
    }
};

int main() {

    // Create an instance of the Solution class.
    Solution solution;

    // Initialize the sorted array and target.
    vector<int> nums = {5, 7, 7, 8, 8, 10};
    int target = 8;

    // Call the searchRange function.
    vector<int> result = solution.searchRange(nums, target);

    // Display the input array.
    cout << "Array: [";
    for (int i = 0; i < nums.size(); i++) {
        cout << nums[i];

        if (i < nums.size() - 1) {
            cout << ", ";
        }
    }
    cout << "]" << endl;

    // Display the target and result.
    cout << "Target: " << target << endl;
    cout << "Output: [" << result[0] << ", " << result[1] << "]" << endl;

    return 0;
}
