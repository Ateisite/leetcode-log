"""
#209 长度最小的子数组 (Minimum Size Subarray Sum)
https://leetcode.cn/problems/minimum-size-subarray-sum/

题目要求：
  给定一个含有 n 个**正整数**的数组 nums 和一个正整数 target，
  找出该数组中「和 >= target」的长度最小的**连续子数组**，
  返回它的长度；不存在就返回 0。

示例：
  输入：target = 7, nums = [2,3,1,2,4,3]
  输出：2（子数组 [4,3] 的和是 7，长度 2 最短）

  输入：target = 11, nums = [1,1,1,1,1,1,1,1]
  输出：0（所有元素加起来才 8，凑不够）

易错点：
  1. 注意是**连续**子数组，不能跳着挑元素
  2. 暴力做法（两重 for 枚举所有区间）是 O(n²)，题目想要 O(n)
  3. 滑动窗口：right 往右扩，sum 累加；
     窗口长度 = right - left + 1
  4. 一旦 sum >= target，就用 **while**（不是 if）不断把 left 右移、sum 减掉，
     因为缩一次之后可能还满足条件，要继续缩
  5. 最小长度初始值设成一个大数（float('inf') 或 len(nums)+1），
     最后如果没被更新过就 return 0
  6. 题目说 nums 全是**正整数** —— 这是滑动窗口成立的前提
     （如果有负数，窗口扩大 sum 不一定变大，方法就失效了）

思路：滑动窗口（右指针扩张，左指针收缩）→ O(n)
"""


class Solution(object):
    def minSubArrayLen(self, target, nums):
        # 在这里写代码
        pass
