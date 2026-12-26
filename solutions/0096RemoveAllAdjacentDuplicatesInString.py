"""
1047. 删除字符串中的所有相邻重复项 (Remove All Adjacent Duplicates in String)
https://leetcode.cn/problems/remove-all-adjacent-duplicates-in-string/
难度：Easy　专题：栈和队列（第 4 题）

题目要求：
  给出由小写字母组成的字符串 s，重复项删除操作会选择两个相邻且相同的字母并删除它们。
  在 s 上反复执行重复项删除操作，直到无法继续删除。
  在完成所有重复项删除操作后返回最终的字符串。答案保证唯一。

示例：
  输入："abbaca"   输出："ca"
    解释：例如，在 "abbaca" 中，我们可以删除 "bb" → "aaca"，
          再删除 "aa" → "ca"，此时无法继续删除。
  输入："azxxzy"   输出："ay"

约束：
  - 1 <= s.length <= 10^5
  - s 仅由小写英文字母组成

名词先搞清楚：
  - 栈 stack：后进先出 —— 最后放进来的元素最先被拿出来。
    用 list 当栈：stack.append(ch) 入栈（放到末尾），stack.pop() 出栈（删掉末尾），
    stack[-1] 看栈顶（最后一个元素，只看不删），not stack 判空。

易错点：
  1. 遍历每个字符，和「栈顶」比，不是和 s 里前一个下标比（删掉后前一个可能已经变了）
  2. 栈非空且栈顶 == ch → 栈顶出栈（这一对这一起消掉）；否则 ch 入栈
  3. `if stack and stack[-1] == ch:` 顺序不能反（先判非空，否则空栈取 stack[-1] 会 IndexError）
  4. 遍历结束把栈里剩的字符拼成字符串返回：`''.join(stack)`
"""


class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        pass
