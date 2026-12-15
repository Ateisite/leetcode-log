"""
#24 两两交换链表中的节点 (Swap Nodes in Pairs)
https://leetcode.cn/problems/swap-nodes-in-pairs/
难度：Medium　专题：链表（第 3 题）

题目要求：
  给你一个链表，**两两交换其中相邻的节点**，并返回交换后链表的头节点。
  你必须在不修改节点内部的值的情况下完成（也就是说，只能改指针，不能把 val 换掉）。

示例：
  输入：head = [1,2,3,4]  → 输出：[2,1,4,3]
  输入：head = []        → 输出：[]
  输入：head = [1]       → 输出：[1]（只有一个节点，没得换）

  约束：节点数 0 ~ 100；0 <= Node.val <= 100

易错点：
  1. 老套路：**dummy 虚拟头节点**。因为原来第 1 个节点会被换到第 2 位，
     头节点变了，用 dummy 统一处理：dummy.next = head；cur = dummy
  2. **循环条件必须同时看两个节点**：
        while cur.next and cur.next.next:
     一个都不能少 —— 只剩 1 个节点时（奇数个）不能换，硬换会摸到 None 报错。
  3. 一次交换涉及 **3 根指针**，一定要**先存后改**，顺序错了就断链：
        first  = cur.next            # 这一对的前一个
        second = cur.next.next       # 这一对的后一个
        cur.next = second            # ① 前驱指向第二个
        first.next = second.next     # ② 第一个接到第二个后面
        second.next = first          # ③ 第二个反过来指第一个
     口诀：**先存两个节点，再接外圈，再互指**。
  4. 交换完这一对，**cur 要跳到这一对的前一个节点**（也就是 first）上，
     下一轮的"前驱"才是对的：cur = first
     （别写 cur = cur.next.next 之类的，容易跳错）
  5. 循环结束后 `return dummy.next`，不是 head（head 已经被换到第二位了）
  6. 只改 `.next`，**不要改 `.val`**（题目明确禁止）

思路：dummy 虚拟头节点 + 当前前驱指针 cur；每次只要后面两个节点都在，
      就把它们对调（改指针），再把 cur 挪到这对里的第一个节点上，继续往后。

Complexity:
  Time: O(n) —— 每个节点只被交换一次
  Space: O(1) —— 只用了几个指针变量

Submission Log:
  2026-12-15: 首次提交 AC（代码由用户自己写，Claude 只做检查和本地验证 7 组）。
      两轮改对：
      第一轮：dummy 写成 dummy = head（拿头节点顶替 dummy，head.next=head 成环）→ 改 ListNode()；
             while 只查 current.next.next（空表/偶数个时 current.next 是 None 会崩）→ 补 and current.next；
             漏了 first.next = second.next（first 原来就指着 second，不改就成环 1→2→1）→ 补上并排到 second.next = first 之前。
      第二轮：通过（含 1..10 全部奇偶长度，环检测无环）。
"""


# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy = ListNode()
        dummy.next = head
        current = dummy
        while current.next and current.next.next:
            first = current.next
            second = current.next.next
            current.next = second
            first.next = second.next
            second.next = first
            current = first
        return dummy.next

