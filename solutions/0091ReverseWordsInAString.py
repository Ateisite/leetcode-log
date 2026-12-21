"""
151. 反转字符串中的单词 (Reverse Words in a String)
https://leetcode.cn/problems/reverse-words-in-a-string/
难度：Medium　专题：字符串（第 4 题）

题目要求：
  给你一个字符串 s，请你反转字符串中 单词 的顺序。
  单词 是由非空格字符组成的字符串，s 中使用至少一个空格将字符串中的单词分隔开。
  返回 单词 顺序颠倒且 单词 之间用单个空格连接的结果字符串。
  注意：输入字符串 s 中可能存在前导空格、尾随空格或者单词间的多个空格；
  返回的结果字符串中，单词间应当仅用单个空格分隔，且不包含任何额外的空格。

示例：
  输入：s = "the sky is blue"      → 输出："blue is sky the"
  输入：s = "  hello world  "      → 输出："world hello"
  输入：s = "a good   example"     → 输出："example good a"

  约束：1 <= s.length <= 10^4；s 仅含英文大小写字母、数字和空格 ' '；s 中至少有一个单词
  进阶：如果字符串在内存中是字符数组，尝试 O(1) 额外空间原地解法

易错点：
  1. `s.split()` 不带参数：自动按「一段连续空白」切分，并去掉首尾空格；
     `s.split(" ")` 会保留空串 ""（"a  b".split(" ") → ['a', '', 'b']），不要用
  2. 反转顺序用 `words[::-1]`（或 words.reverse()）
  3. 拼回去用 `' '.join(...)` —— 单个空格作分隔符，不要写成 `''.join`
  4. 返回值是字符串；列表不是答案
  5. 进阶原地写法（三步：整串反转 → 每个单词反转 → 清多余空格）是 C/数组版本的要求，
     Python 字符串不可变，面试写三行 split/join 即可，口述进阶思路

思路：
  `s.split()` 得到单词列表（自动处理首尾空格 + 单词间多个空格）；
  `[::-1]` 把单词顺序倒过来；`' '.join(...)` 用单个空格拼回字符串。

Complexity:
  Time: O(n)（split 扫一遍，join 扫一遍）
  Space: O(n)（单词列表 + 新字符串）

Submission Log:
  2026-12-21  代写（Claude 写 + 本地多组用例验证，待力扣提交）
  写法：split() → [::-1] → ' '.join，O(n) / O(n)
  关键：
    - split() 不带参数才是「任意空白 + 去首尾空」，split(" ") 会留下空串
    - join 的引号里是一个空格 ' '
    - 进阶：整串反转 → 每词反转 → 清多余空格（双指针移除空格，#27 的慢指针思想）
  卡点：待自己再默一遍
"""


class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        return ' '.join(s.split()[::-1])
