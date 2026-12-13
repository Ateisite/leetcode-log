"""
#203 移除链表元素 (Remove Linked List Elements)
https://leetcode.cn/problems/remove-linked-list-elements/
难度：Easy　专题：链表（第 1 题）

题目要求：
  给你一个链表的头节点 head 和一个整数 val，
  请你删除链表中**所有**满足 Node.val == val 的节点，并返回**新的头节点**。

示例：
  输入：head = [1,2,6,3,4,5,6], val = 6
  输出：[1,2,3,4,5]

  输入：head = [], val = 1
  输出：[]

  输入：head = [7,7,7,7], val = 7
  输出：[]

易错点：
  1. **头节点本身也可能要被删**。如果第一版写成 `cur = head; while cur.next:`，
     那 head 自己等于 val 的情况就永远删不掉（[7,7,7,7] val=7 会返回原链表）。
     解决办法是**虚拟头节点（dummy）**：
        dummy = ListNode()      # 一个不存有效数据的假节点
        dummy.next = head
     这样真正的 head 前面永远有个"垫背的"，所有节点都用同一套逻辑删。
     最后 return dummy.next（不是 return head）。
  2. 判断该删的是 `cur.next`，不是 `cur`。写法固定：
        if cur.next.val == val:
            cur.next = cur.next.next      # 跳过被删的那个
            # ⚠️ 这里不要 cur = cur.next！删完之后 cur 原地不动，
            #   因为新的 cur.next 可能还是 val，要继续检查
        else:
            cur = cur.next                # 只有没删的时候才往前走
  3. 循环条件是 `while cur.next:`（不是 while cur），
     因为要访问 cur.next.val，cur.next 必须是真实节点
  4. 遍历结束别忘了 `return dummy.next`，返回的是新链表的头
  5. 这题和 2026-10-22 做的 #206 反转链表一样，都用了 dummy 虚拟头节点，
     可以先翻 solutions/0031ReverseLinkedList.py 对照手感

思路：虚拟头节点 + 单指针遍历，遇到 val 就"跳过"它 → O(n)

Idea:
  核心问题是**头节点本身也可能要被删**。如果从 head 开始遍历、只检查 cur.next，
  那 head 自己等于 val 就永远删不掉（[7,7,7,7] val=7 会返回原链表）。
  解决办法是垫一个**虚拟头节点 dummy**：dummy.next = head，
  这样真正的 head 变成了"dummy 的下一个"，和链表中任何节点待遇一样，
  全部用同一套逻辑删；最后 return dummy.next（不是 head，head 可能已被删）。

  循环体固定两分支：
    if cur.next.val == val:  cur.next = cur.next.next   # 跳过被删节点，cur 原地不动
    else:                    cur = cur.next             # 只有没删才往前走
  ⚠️ 删除那一支**不能**写 cur = cur.next —— 跳过一个之后新的 cur.next 可能还是 val
     （[1,1] val=1 就是这样），必须原地再检查一次。

  和 2026-10-22 做的 #206 反转链表用的是同一个 dummy 技巧（当时叫 reverse）。

Complexity:
  Time: O(n) —— 每个节点只看一次
  Space: O(1) —— 只用了几个指针

Submission Log:
  2026-12-13: 代码由 Claude 写，本地 8 组用例验证通过（含 [7,7,7,7] 全删、
              [1] 头节点被删、[2,1,2] 首尾都被删），用户负责理解 + 力扣提交。
"""


# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def removeElements(self, head, val):
        # 虚拟头节点：垫在 head 前面，这样 head 自己也能被同一套逻辑删掉
        dummy = ListNode()
        dummy.next = head

        cur = dummy
        while cur.next:                    # 要访问 cur.next.val，所以 cur.next 必须存在
            if cur.next.val == val:
                cur.next = cur.next.next   # 跳过被删的那个；cur 原地不动，下一个可能还是 val
            else:
                cur = cur.next             # 只有没删的时候才往前走
        return dummy.next                  # 返回新链表的头，不是 head
