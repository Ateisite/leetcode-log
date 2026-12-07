"""
#704 二分查找 (Binary Search)
https://leetcode.cn/problems/binary-search/

题目要求：
  给定一个**升序排列**的数组 nums 和一个目标值 target，
  找到 target 的下标；不存在返回 -1。

示例：
  输入：nums = [-1,0,3,5,9,12], target = 9
  输出：4

  输入：nums = [-1,0,3,5,9,12], target = 2
  输出：-1

易错点：
  1. 前提：数组必须是**有序**的（升序）
  2. 双指针 left=0, right=len-1，mid = (left+right)//2
  3. nums[mid] == target → 找到
  4. nums[mid] < target → 目标在右边，left = mid+1
  5. nums[mid] > target → 目标在左边，right = mid-1
  6. 循环条件：left <= right（注意有等号！）

思路：二分查找 —— 每次砍一半，O(log n)
"""


class Solution(object):
    def search(self, nums, target):
        # 在这里写代码
        pass
