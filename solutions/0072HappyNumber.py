"""
#202 快乐数 (Happy Number)
https://leetcode.cn/problems/happy-number/

题目要求：
  「快乐数」：把一个数替换成它每位数字的平方和，重复这个过程：
  - 最终变成 1 → 快乐数，返回 True
  - 无限循环，永远变不到 1 → 返回 False

示例：
  输入：n = 19
  1² + 9² = 82
  8² + 2² = 68
  6² + 8² = 100
  1² + 0² = 1  → True

易错点：
  1. 每位平方和：sum(int(d) ** 2 for d in str(n))
  2. 怎么知道「无限循环」？—— 用 set 记录见过的数
  3. 重复出现 = 陷入循环 → 返回 False
  4. n == 1 → True（在循环里判断或循环外判断都行）

思路：不断算平方和，用 set 记录见过的数防死循环

Idea:
  不断算各位平方和，用 set 记录见过的数；
  重复出现 = 陷入循环 → False；变成 1 → True。

Complexity:
  Time: O(log n) 每步
  Space: O(log n)

Submission Log:
  2026-12-02: 首次提交，一次 AC
"""


class Solution(object):
    def isHappy(self, n):
        seen = set()
        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            n = sum(int(d)**2 for d in str(n))
        return True
