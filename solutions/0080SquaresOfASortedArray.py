"""
#977 有序数组的平方 (Squares of a Sorted Array)
https://leetcode.cn/problems/squares-of-a-sorted-array/

题目要求：
  给定一个按**非递减**顺序排列的整数数组 nums（里面有负数），
  返回每个数平方后组成的新数组，要求结果也按**非递减**顺序排列。

示例：
  输入：nums = [-4,-1,0,3,10]
  输出：[0,1,9,16,100]

  输入：nums = [-7,-3,2,3,11]
  输出：[4,9,9,49,121]

易错点：
  1. 不能直接把每个元素平方就完事 —— 负数平方后会变大，
     比如 -4 的平方 16 比 3 的平方 9 还大，平方后数组不再是升序
  2. 最省事的做法是「平方 + 整体排序」= O(n log n)，能过但拿不到最优
  3. 关键观察：平方后**最大的值一定出现在数组的两头**（最左或最右），
     绝不会在中间 —— 因为绝对值最大的一定在最边上
  4. 所以用双指针 left=0 / right=len-1，每次比 abs 后取大的那个，
     **从后往前**填结果数组（res 先开好长度 n，用下标 k 从 n-1 递减）
  5. 注意题目要的是新数组，不用原地改 nums

思路：双指针从两头往中间夹，谁绝对值大谁先填到结果末尾 → O(n)

Idea:
  nums 是升序，但平方后最大的值一定在**两头**（负数平方会变大）。
  所以 left=0 / right=len-1，每轮比 abs(nums[left]) 和 abs(nums[right])，
  谁大就把它平方后写进 result 的**最后一格**，然后指针往中间走一格。
  n 从 len-1 开始递减，最终 left==right 时把最后 1 个元素填进 result[0]。

  两个量别混用：result 的长度是 len(nums)（这里写成 n+1），
  n 只是「当前要填的下标」。

Complexity:
  Time: O(n) —— 每个元素只被写一次
  Space: O(n) —— 结果数组（不算返回值则是 O(1)）

Submission Log:
  2026-12-11: 首次提交 AC（踩坑：abs(left) 比成了下标而不是数值；
              result[n] 越界；if/else 两条分支下标口径不一致；
              while 漏等号少填一格；n 改成 len-1 后 result 长度跟着变短）
"""


class Solution(object):
    def sortedSquares(self, nums):
        n = len(nums) - 1
        result = [0] * (n + 1)
        left, right = 0, len(nums) - 1
        while left <= right:
          if abs(nums[left]) >= abs(nums[right]):
              result[n] = nums[left] ** 2
              left += 1
          else:
              result[n] = nums[right] ** 2
              right -= 1
          n -= 1
        return result
            
