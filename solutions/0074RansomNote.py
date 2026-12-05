"""
#383 赎金信 (Ransom Note)
https://leetcode.cn/problems/ransom-note/

题目要求：
  给定两个字符串 ransomNote 和 magazine，
  判断 ransomNote 能不能由 magazine 里的字符组成。
  magazine 里的每个字符只能用一次。

示例：
  输入：ransomNote = "aa", magazine = "aab"
  输出：True（magazine 有两个 a，够用）

  输入：ransomNote = "aa", magazine = "ab"
  输出：False（magazine 只有一个 a，不够）

易错点：
  1. 用字典/Counter 统计 magazine 里每个字符的次数
  2. 遍历 ransomNote，每用一个字符就减 1
  3. 减到负数 → 不够用 → False
  4. 全部够用 → True

思路：哈希计数（和 #454 的 count.get 是一个套路）

Idea:
  统计 magazine 每个字符的库存；
  遍历 ransomNote 每用一个减一，库存变负 → False。

Complexity:
  Time: O(n+m)
  Space: O(1)（26 个字母）

Submission Log:
  2026-12-04: 首次提交，一次 AC
"""


class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        counts = {}
        for c in magazine:
            counts[c] = counts.get(c,0)+1
        for c in ransomNote:
            counts[c] = counts.get(c,0)-1
            if counts[c] < 0:
                return False
        return True
