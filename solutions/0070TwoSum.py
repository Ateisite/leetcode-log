"""
#1 两数之和 (Two Sum)
https://leetcode.cn/problems/two-sum/

题目要求：
  给定一个整数数组 nums 和一个目标值 target，
  找出和为 target 的两个数的**下标**，返回这两个下标的数组。
  每种输入只会有一个答案，同一个元素不能使用两次。

示例：
  输入：nums = [2,7,11,15], target = 9
  输出：[0,1]（因为 2 + 7 = 9）

易错点：
  1. 返回的是下标，不是值
  2. 暴力双重循环 O(n²) 会超时，要用哈希表 O(n)
  3. 核心思路：遍历时查「target - 当前数」在不在哈希表里
  4. 先查后存（防止把当前数自己也算进去）

思路：哈希表，一次遍历

Idea:
  边遍历边建哈希表：查「target - num」在不在表里，在就返回；
  不在就把自己存进去。先查后存，O(n)。

Complexity:
  Time: O(n)
  Space: O(n)

Submission Log:
  2026-11-30: 首次提交，一次 AC
"""


class Solution(object):
    def twoSum(self, nums, target):
        seen = {}                        # 值 → 下标
        for i, num in enumerate(nums):
            complement = target - num    # 我需要的搭档
            if complement in seen:       # 搭档之前见过？
                return [seen[complement], i]   # 找到了！
            seen[num] = i                # 没见过，把自己记下来
        return []

