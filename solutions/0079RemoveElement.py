"""
#27 移除元素 (Remove Element)
https://leetcode.cn/problems/remove-element/

题目要求：
  给定数组 nums 和一个值 val，移除所有等于 val 的元素。
  返回移除后数组的**新长度 k**；前 k 个元素就是移除后的结果，
  后面的可以不管。尽量**原地**完成（额外空间 O(1)）。

示例：
  输入：nums = [3,2,2,3], val = 3
  输出：2（新的前两个元素是 [2,2]）

易错点：
  1. 双指针：fast 遍历所有元素，slow 记录「不等于 val」的位置
  2. nums[fast] != val 时，nums[slow] = nums[fast]，slow 右移
  3. 返回 slow 就是新长度
  4. 原地修改，不返回数组本身

思路：双指针（一慢一快）
"""


class Solution(object):
    def removeElement(self, nums, val):
        slow = 0
        for fast in range(len(nums)):
            
            if nums[fast] != val:
                nums[slow] = nums[fast]
                slow += 1
        return slow
                
