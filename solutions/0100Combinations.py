"""
77. 组合 (Combinations)
https://leetcode.cn/problems/combinations/
难度：Medium　专题：回溯算法（第 1 题）—— 新专题开始

题目要求：
  给定两个整数 n 和 k，返回范围 [1, n] 中所有可能的 k 个数的组合。
  你可以按 任何顺序 返回答案。

示例：
  输入：n = 4, k = 2
  输出：[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
  输入：n = 1, k = 1
  输出：[[1]]

约束：
  - 1 <= n <= 20
  - 1 <= k <= n

名词先搞清楚：
  - 回溯：其实就是「试错」。一条路走到底，走不通或者走到了，就退回来换一个选择再试。
    代码结构永远长一个样：
        def backtrack(...):
            if 到终点: 收集结果; return
            for 每个可选分支:
                做选择
                backtrack(下一层)
                撤销选择
  - 组合 vs 排列：组合不看顺序（[1,2] 和 [2,1] 是同一个）。
    所以这里人为规定「后选的数必须更大」——这一层选了 i，下一层只能从 i+1 开始，
    这样 [2,1] 这种重复就不会出现；排列题（#46）才需要 visited 数组。

易错点（自己写时对照）：
  1. 收集结果要**拷贝**：res.append(path[:])，直接 append(path) 存的是引用，后面 pop 会把结果改空
  2. 循环从 start 开始：for i in range(start, n + 1)，不是从 1 开始
  3. 递归传的是 i + 1：backtrack(i + 1)，不是 start + 1
  4. 递归回来后要 path.pop() 撤销选择（回溯的核心）
  5. 终止条件放最前面：if len(path) == k: res.append(path[:]); return

思路：
  path 存当前已经选的数，start 存这一层从哪个数开始选：
  - 选够了（len(path) == k）→ 把 path 拷一份放进 res，返回
  - 否则 for i in range(start, n + 1)：选 i（path.append）、递归下一层（backtrack(i + 1)）、撤销（path.pop）
  - 剪枝（进阶）：这一层若剩余的数不够凑满 k 个，就不用再循环了
    （range 的右端改成 n - (k - len(path)) + 2）

Complexity:
  Time: O(n * C(n, k))　C(n, k) 个组合，每个拷贝一份长度 k 的 path
  Space: O(k)　递归栈深度 + path 长度
"""


class Solution(object):
    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """
        res = []
        path = []

        def backtrack(start):
            if len(path) == k:
                res.append(path[:])
                return
            for i in range(start, n + 1):
                path.append(i)
                backtrack(i + 1)
                path.pop()

        backtrack(1)
        return res
