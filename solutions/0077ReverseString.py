"""
#344 反转字符串 (Reverse String)
https://leetcode.cn/problems/reverse-string/

题目要求：
  给定一个字符数组 s，将它**原地反转**。
  要求：不返回值，直接修改 s；额外空间 O(1)。

示例：
  输入：s = ["h","e","l","l","o"]
  输出：["o","l","l","e","h"]

易错点：
  1. 双指针：left 从头，right 从尾
  2. 交换两个元素：s[left], s[right] = s[right], s[left]
  3. 循环条件：left < right（相遇就停）
  4. 这题不需要 return（原地修改）

思路：双指针，两端交换，往中间走

Idea:
  left 从头 right 从尾，交换后各往中间走一步，相遇即完成。

Complexity:
  Time: O(n)
  Space: O(1) — 原地交换

Submission Log:
  2026-12-07: 首次提交，一次 AC（双指针首次实战）
"""


class Solution(object):
    def reverseString(self, s):
        left, right = 0,len(s)-1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
