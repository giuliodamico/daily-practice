"""
Title: Two Sum
Date: 2026-12-20
Category: leetcode
Source: https://leetcode.com/problems/two-sum/
Difficulty: Easy

Problem: Given an array of integers nums and an integer target, return the
indices of the two numbers that add up to target. Each input has exactly one
solution, and the same element cannot be used twice.

Approach: One pass with a hash map from value to index. For each number,
check whether its complement (target - n) was already seen; if so, return
both indices, otherwise record the current number. Checking before inserting
keeps an element from pairing with itself.

Complexity: time O(n), space O(n) for the hash map.
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in seen:
                return [seen[complement], i]
            seen[n] = i
        return []


if __name__ == "__main__":
    # Tests: CI runs this file, so every assert here must pass.
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]

    # Duplicate values: the same element is not used twice.
    assert s.twoSum([3, 3], 6) == [0, 1]

    # Negatives and zero.
    assert s.twoSum([-3, 4, 3, 90], 0) == [0, 2]
    assert s.twoSum([0, 4, 3, 0], 0) == [0, 3]

    # No pair.
    assert s.twoSum([1, 2, 3], 100) == []

    print("All tests passed.")
