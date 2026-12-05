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

Idea:
  排序后固定 i，双指针 left/right 从两端往中间夹：
  和太小 left 右移，太大 right 左移，等于 0 记录。
  去重三处：i 跳过重复、找到后 left/right 各跳过重复。
  nums[i] > 0 提前 break。

Complexity:
  Time: O(n²) — 排序 O(n log n) + 双指针 O(n²)
  Space: O(log n)

Submission Log:
  2026-12-05: 首次提交，一次 AC
"""


class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        res = []
        for i in range(len(nums) - 2):
            if  nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i-1]:
                continue 
            left, right = i + 1, len(nums) - 1
            
            while left < right:
              s = nums[i] + nums[left] + nums[right]
              if s < 0:
                  left += 1
              elif s > 0:
                  right -= 1
              else:
                  res.append([nums[i], nums[left], nums[right]])
                  while left < right and nums[left] == nums[left+1]:   # ④ 去重
                    left += 1
                  while left < right and nums[right] == nums[right-1]: # ⑤ 去重
                      right -= 1
                  left += 1
                  right -= 1
        return res

            
            
