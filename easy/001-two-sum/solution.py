"""
1. Two Sum
Difficulty: Easy
Topics: Array, Hash Table
https://leetcode.com/problems/two-sum/description/
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dict_nums = {}
        for i, num in enumerate(nums):
            difference = target - num
            if difference in dict_nums:
                return [i, dict_nums[difference]]
            dict_nums[num] = i
