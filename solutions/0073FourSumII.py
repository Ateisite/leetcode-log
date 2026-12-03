"""
#454 四数相加 II (4Sum II)
https://leetcode.cn/problems/4sum-ii/

题目要求：
  给定四个整数数组 A、B、C、D，统计有多少个元组 (i, j, k, l) 使得
  A[i] + B[j] + C[k] + D[l] = 0。

示例：
  输入：A = [1,2], B = [-2,-1], C = [-1,2], D = [0,2]
  输出：2
  （两个元组：(0,0,0,1) 和 (1,1,0,1)）

易错点：
  1. 暴力四重循环 O(n⁴) 会超时
  2. 分两组：A+B 的所有和存进哈希表（值→出现次数）
  3. 再遍历 C+D，查「-(C+D 的和)」在不在表里
  4. 找到时加的是**出现次数**（不是 +1）

思路：两两分组，哈希表存 A+B 的和
"""


class Solution(object):
    def fourSumCount(self, A, B, C, D):
        # 在这里写代码
        pass
