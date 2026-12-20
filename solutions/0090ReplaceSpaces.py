"""
剑指 Offer 05 替换空格 (Replace Spaces)
https://leetcode.cn/problems/ti-huan-kong-ge-lcof/
难度：Easy　专题：字符串（第 3 题）

题目要求：
  请实现一个函数，把字符串 s 中的每个空格替换成 "%20"。

示例：
  输入：s = "We are happy."
  输出："We%20are%20happy."

  约束：0 <= s.length <= 10000

易错点：
  1. 字符串不可变，不能写 s[i] = "%20"；用列表收集片段，最后 ''.join
  2. 一个空格要换成 3 个字符 "%20"（不是 1 个字符）
  3. `s.replace(" ", "%20")` 一行能过，但本题是练习手动扫描，先自己写
  4. 直接 `for ch in s` 拿字符即可，不需要下标
  5. 最后要 `return` 拼接结果，别漏

思路：
  新建列表 res，遍历 s 的每个字符 ch：
    - 是空格 → res.append("%20")
    - 不是空格 → res.append(ch)
  最后 ''.join(res) 拼成新字符串。
  本质是「边扫边建新串」，O(n) 一次遍历。

Complexity:
  Time: O(n)（每个字符只看一次，join 一次分配）
  Space: O(n)（新串 + 列表）

Submission Log:
  2026-12-20  AC（力扣提交，12-21 补做）
  写法：for ch in s 列表收集 + ''.join，O(n) / O(n)
  关键：
    - 字符串不可变 → list 收集片段，最后 ''.join
    - 一个空格换成 3 个字符 "%20"
    - 工程里可 s.replace(" ", "%20")，面试手写用遍历
  卡点：无（同类题 #541 已练过 list + join）
"""


class Solution(object):
    def replaceSpace(self, s):
        """
        :type s: str
        :rtype: str
        """
        res = []
        for ch in s:
            if ch == ' ':
                res.append('%20')
            else:
                res.append(ch)
        return ''.join(res)
