"""
20. 有效的括号 (Valid Parentheses)
https://leetcode.cn/problems/valid-parentheses/
难度：Easy　专题：栈和队列（第 3 题）

题目要求：
  给定一个只包括 '('，')'，'{'，'}'，'['，']' 的字符串 s，判断字符串是否有效。
  有效字符串需满足：
    - 左括号必须用相同类型的右括号闭合
    - 左括号必须以正确的顺序闭合
    - 每个右括号都有一个对应的相同类型的左括号

示例：
  输入：s = "()"      输出：true
  输入：s = "()[]{}"  输出：true
  输入：s = "(]"      输出：false
  输入：s = "([])"    输出：true
  输入：s = "([)]"    输出：false

约束：
  - 1 <= s.length <= 10^4
  - s 仅由括号 '()[]{}' 组成

名词先搞清楚：
  - 有效括号的配对有「后进先出」的嵌套顺序：最近压进来的左括号要先被闭合。
  - 栈 stack：后进先出，正好把左括号一个个压进去；遇到右括号时先看栈顶最近那个左括号配不配。

易错点：
  1. 长度是奇数直接 False（括号成对出现，落单必不合法）
  2. 遇到左括号 → 入栈；遇到右括号 → 栈空则 False，再看栈顶是否配对的左括号，不配 → False，配 → pop
  3. 遍历结束后栈必须为空（还剩没闭合的左括号 → False）
  4. 用字典把右括号映射到对应的左括号，比 if/elif 链干净

思路：
  一个栈（用 list）存「还没闭合的左括号」：
  - pairs = {')': '(', ']': '[', '}': '{'}；`if char in pairs:` 成立就是右括号（in 查的是键）
  - 右括号：栈空 → return False（没有左括号可配）；栈顶 `stack[-1]` 等于 `pairs[char]` → `stack.pop()` 闭合；
    不相等 → `else: return False`
  - 左括号：`stack.append(char)`
  - 遍历结束：`len(stack) != 0` → False（还有没闭合的），否则 True

Complexity:
  Time: O(n)（每个字符进出栈各一次）
  Space: O(n)（最坏全是左括号）

Submission Log:
  2026-12-25 AC（自己写；栈和队列专题第 3 题）
  - 四处订正：`'}'` 映射误写成 `'['`；`stack.pop(0)` 删错端（栈顶是末尾，改 `pop()`）；
    `s.pop(0)` 对 str 不成立（循环里已有 `char`，改 `stack.append(char)`）；
    漏了「不配对 → return False」的 else 分支
  - 一度把 `==` 写成 `return False`（反了）：相等=配对成功要 pop，不等才判死
"""


class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        pairs = {
            ')':'(',
            ']':'[',
            '}':'{'
        }
        if len(s) %2 != 0:
            return False
        stack = []
        for char in s:
            if char in pairs:
                 if len(stack) == 0:
                      return False
                 if pairs[char] == stack[-1]:
                      stack.pop()
                 else:
                      return False
                 
            else:
                stack.append(char)
        if len(stack) != 0:
              return False
        return True
                
                
