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

Idea:
  用 left / right 圈住「还没被排除的区间」，取中点 mid 跟 target 比：
  相等就返回；target 更大说明答案在右半边，把 left 挪到 mid+1；
  更小说明在左半边，把 right 挪到 mid-1。区间空了（left > right）就是没找到。

  区间写法 left=0, right=len-1 = 左闭右闭 [left, right]，
  所以 while 用 left <= right —— left==right 时区间还剩 1 个元素，必须再比一次。

Complexity:
  Time: O(log n) —— 每轮砍掉一半
  Space: O(1) —— 只有 left / right / mid 三个变量

Submission Log:
  2026-12-08: 首次提交 AC（踩坑：mid 写在循环外只算一次 → 死循环；漏 return -1；
              多写了 nums[0]/nums[-1] 越界预处理，空数组会 IndexError）
"""


class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums)-1
        
        while left <= right:
            mid = (left + right)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] >  target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
        return -1
