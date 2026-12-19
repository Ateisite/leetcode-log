"""
#541 反转字符串 II (Reverse String II)
https://leetcode.cn/problems/reverse-string-ii/
难度：Easy　专题：字符串（第 2 题）

题目要求：
  给定一个字符串 s 和一个整数 k，从字符串开头算起，每计数至 2k 个字符，
  反转这 2k 个字符中的前 k 个字符。
  - 如果剩余字符少于 k 个，则将剩余字符全部反转；
  - 如果剩余字符小于 2k 但大于或等于 k 个，则反转前 k 个字符，其余字符保持原样。
  （Python 字符串不可变，要返回一个新字符串）

示例：
  输入：s = "abcdefg", k = 2
  输出："bacdfeg"
  （前 4 个字符 "abcd" 反转前 2 个 → "bacd"；剩余 "efg" 少于 2k=4 但 ≥ 2，
    反转前 2 个 "ef" → "fe"，得到 "bacdfeg"）

  输入：s = "abcd", k = 2
  输出："bacd"

  约束：1 <= s.length <= 10^4；s 仅由小写英文字母组成；1 <= k <= 10^4

易错点：
  1. 字符串不可变，不能写 s[i] = ...；要么用切片反转后拼接，要么先 list(s) 再原位交换
  2. 每段的长度是 2k 不是 k：`range(0, len(s), 2 * k)`
  3. 每段的前 k 个是 `s[i:i+k]`（要反转），后面的 `s[i+k:i+2*k]` 原样拼回去
  4. Python 切片越界不会报错（自动截到末尾），所以「不足 k 个」和「k 到 2k 之间」
     两种情况用同一套切片逻辑就能覆盖，不用单独 if 判断
  5. 反转片段用切片 `[::-1]`：`s[i:i+k][::-1]`
  6. 拼接用 `''.join(parts)`

思路：按每段 2k 分块处理。
      for i in range(0, len(s), 2 * k) 枚举每段起点；
      每段 = 前 k 个反转 s[i:i+k][::-1] + 后 k 个原样 s[i+k:i+2*k]，
      放进 part 列表，最后 ''.join(part)。
      切片越界自动截断，所以「剩余不足 k」和「剩 k~2k」两种情况同一套逻辑覆盖，不用 if。

Complexity:
  Time: O(n)（每个字符只被复制常数次；list 收集 + join 一次拼接，避免 += 反复重建）
  Space: O(n)（要拼出新字符串）

Submission Log:
  2026-12-19  AC（力扣提交）
  写法：range 步长 2k 分段 + 切片反转 + list.append / ''.join，O(n) / O(n)
  关键：
    - 步长是 2k：`range(0, len(s), k * 2)`，不是 k
    - 前 k 个 `s[i:i+k][::-1]` 反转；后段 `s[i+k:i+2*k]` 原样拼回
    - 切片越界自动截到末尾 → 剩余不足 k / 剩 k~2k 不用单独 if
    - 用 part.append + ''.join，而不是 res +=（字符串不可变，+= 每轮重抄整串，最坏 O(n²)）
  初稿卡点：`str` 覆盖内置类型 / 切片写成逗号 `[i+k, i+2k]` 且 2k 漏 `*` /
            `res =` 每轮覆盖前段 → 三处改对后 AC
"""


class Solution(object):
    def reverseStr(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        part = []
        for i in range(0, len(s), k * 2):
            part.append( s[i:i + k][::-1] + s[i + k: i + 2*k])
        return ''.join(part)
