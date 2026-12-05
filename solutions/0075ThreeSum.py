"""
#15 三数之和 (3Sum)
https://leetcode.cn/problems/3sum/

题目要求：
  给定一个整数数组 nums，找出所有和为 0 的**不重复**三元组。
  结果里不能有重复的三元组。

示例：
  输入：nums = [-1,0,1,2,-1,-4]
  输出：[[-1,-1,2],[-1,0,1]]

易错点：
  1. 先排序！排序后才能用双指针
  2. 双指针：left 从 i+1 开始，right 从末尾开始
      和太小 → left 右移；和太大 → right 左移
  3. 去重三处：
      - i 跳过重复的
      - 找到答案后 left、right 各自跳过重复的
  4. nums[i] > 0 可以提前结束（最小的都 > 0，不可能凑成 0）

思路：排序 + 双指针（新套路！）
"""


class Solution(object):
    def threeSum(self, nums):
        # 在这里写代码
        pass
