"""
#349 两个数组的交集 (Intersection of Two Arrays)
https://leetcode.cn/problems/intersection-of-two-arrays/

题目要求：
  给定两个数组 nums1 和 nums2，返回它们的交集。
  结果中每个元素必须是唯一的，可以任意顺序。

示例：
  输入：nums1 = [1,2,2,1], nums2 = [2,2]
  输出：[2]

  输入：nums1 = [4,9,5], nums2 = [9,4,9,8,4]
  输出：[9,4]

易错点：
  1. 结果要去重（每个元素只出现一次）
  2. set 集合自带去重，交集用 & 或 intersection
  3. 返回要转成 list

思路：set 交集，一行搞定

Idea:
  set 去重，& 求交集，再转回列表。

Complexity:
  Time: O(n+m)
  Space: O(n+m)

Submission Log:
  2026-12-01: 首次提交，一次 AC
"""


class Solution(object):
    def intersection(self, nums1, nums2):
        return list(set(nums1)&set(nums2))
