"""
#19 删除链表的倒数第 N 个结点 (Remove Nth Node From End of List)
https://leetcode.cn/problems/remove-nth-node-from-end-of-list/
难度：Medium　专题：链表（第 4 题）

题目要求：
  给你一个链表的头节点 head，删除它的**倒数第 n 个结点**，返回删除后链表的头节点。

示例：
  输入：head = [1,2,3,4,5], n = 2   → 输出：[1,2,3,5]
  输入：head = [1], n = 1           → 输出：[]
  输入：head = [1,2], n = 1         → 输出：[1]

  约束：节点数 1 ~ 30；0 <= Node.val <= 100；1 <= n <= 节点数
  进阶：能用一次遍历做完吗？

易错点：
  1. **一次遍历 → 快慢指针**。链表没有"倒数"的下标，得用两个指针保持固定距离：
        fast 先走 n+1 步 → 然后 fast 和 slow 一起走 → fast 走到 None 时 slow 刚好停在**要删节点的前一位**
  2. **为什么是 n+1 步，不是 n 步？** 删除要有"前驱"才能接上：slow.next = slow.next.next。
     如果 fast 先走 n 步，fast 到 None 时 slow 停在**被删节点本身**上，删不掉。
     （和 #707 的"差一步"同一个坑）
  3. **老规矩：dummy 虚拟头节点**。要删的可能就是头节点（比如 n == 链表长度），
     有了 dummy 才不用单独写"删头"的逻辑。
  4. 标准骨架：
        dummy = ListNode()
        dummy.next = head
        fast = slow = dummy
        for _ in range(n + 1):        # 快指针先走 n+1 步
            fast = fast.next
        while fast:                   # 一起走到 fast 出界
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next    # slow 是前驱，跳过被删节点
        return dummy.next
  5. 循环里 **先动 fast 再动 slow**（谁先谁后都行，只要两个都前进），但别写成
     `while fast is not None and fast.next is not None` —— slow 会少走一步。
  6. 最后 `return dummy.next`，不是 head。
  7. 全程只改 .next，**不要改 val**。

思路：dummy + 快慢指针。快指针先出发 n+1 步，之后两个指针同速前进，
      快指针走出链表时，慢指针正好站在倒数第 n 个节点的前驱上，删掉它的下一个即可。

Complexity:
  Time: O(L) —— 一次遍历（fast 走完全程，slow 跟着走）
  Space: O(1) —— 只用了 dummy + 两个指针

Submission Log:
  2026-12-16  AC（本地 5 组用例 + 力扣提交一次过）

  最终写法：dummy + 快慢指针（固定距离）
    fast 先走 n 步 → while fast.next: 两个一起走 → slow 停在**前驱** → slow.next = slow.next.next
  等价写法：fast 先走 n+1 步 + while fast（走到 None）；两种都行，关键是配套
    ⚠️ range(n) 配 while fast 会少一格：slow 停在**被删节点本身**上（[1,2] n=2 删成 [1]）

  这题踩的坑（都是之前出现过的）：
    - dummy = ListNode() 之后又写 dummy = head，把虚拟节点覆盖掉了
    - slow, fast = dummy（ListNode 不能拆包）→ 要写 slow, fast = dummy, dummy
    - for _ in n（int 不能遍历）→ for _ in range(n)
"""


# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        dummy = ListNode()
        dummy.next = head
        slow, fast = dummy, dummy
        for _ in range(n):
            fast = fast.next
        while fast.next:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next
        return dummy.next

