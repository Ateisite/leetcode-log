"""
面试题 02.07 链表相交 (Intersection of Two Linked Lists)
https://leetcode.cn/problems/intersection-of-two-linked-lists-lcci/
难度：Easy　专题：链表（第 5 题）

题目要求：
  给你两个单链表的头节点 headA 和 headB，找出并返回它们**相交的起始节点**；
  如果两个链表没有交点，返回 None。题目保证整个链式结构无环。

示例：
  输入：listA = [4,1,8,4,5], listB = [5,0,1,8,4,5]（skipA = 2, skipB = 3）
  输出：返回值为 8 的节点
        （A 从 4 走 2 步到 8，B 从 5 走 3 步到的是同一个节点 8）

  输入：listA = [0,9,1,2,4], listB = [3,2,4]（skipA = 3, skipB = 1）
  输出：返回值为 2 的节点

  输入：listA = [2,6,4], listB = [1,5]（无公共部分）
  输出：None

  约束：节点数 0 ~ 3*10^4；1 <= Node.val <= 10^5
  进阶：空间复杂度 O(1)

易错点：
  1. **比的是节点对象，不是值**：`if a == b` 是"同一个对象"。
     写 `a.val == b.val` 会把"值碰巧相同的两个不同节点"误判成交点。
  2. **返回的也是节点本身**：`return headA`（或 `return b`）/ `return None`，不是 `.val`。
  3. 两条链表长度可能不同，必须先**对齐尾巴**（它们只可能从尾巴那边开始重合）：
       先各走一遍算 lenA、lenB
       → 长的那个先走 |lenA - lenB| 步
       → 两个一起走，第一次 `a == b` 就是交点
  4. 算长度时用**临时指针**（`cur = headA`）去走，别把 headA / headB 弄丢，后面还要用。
  5. 没有交点时，两边最后同时走到 None，循环自然结束 → `return None`。
  6. 别用两层 for 比（O(n*m)）；也别只拿 val 建集合（值重复就错）。
  7. 进阶 O(1) 空间（不数长度）：指针 a 走完 A 就跳到 headB，b 走完 B 就跳到 headA，
     两个指针会同时到达交点，或同时变成 None。

思路：互补双指针（进阶写法，代码最短）。
      a 从 A 出发，走完 A 就跳到 B 的开头；b 从 B 出发，走完 B 就跳到 A 的开头。
      这样两个指针**走的总路程一样长**（都是 lenA + lenB）：
        - 有交点时：它们会在走完同样多步后**同时到达交点**；
        - 没交点时：它们会在走完同样多步后**同时变成 None**。
      所以只要 `while a != b` 同步走，停下来时 a 就是答案（交点 或 None）。

      另一种同样正确、更好想到的是「长度对齐」：先各走一遍算长度，长的先走差值步再同步走。
      两者时间 O(n+m)、空间 O(1)。当前采用互补指针写法。

Complexity:
  Time: O(n + m) —— 最多各遍历两遍
  Space: O(1)

Submission Log:
  2026-12-17  AC（力扣提交）
  写法：第一版自己写的是「长度对齐」——两遍数长度 + if/else 让长的先走差值；
        检查通过后觉得冗余，改成「互补双指针」6 行版（`while a != b` + 两行三元表达式）。
        两种都对，O(n+m) 时间 / O(1) 空间；最终提交的是互补双指针版。
  关键：a 的路线 = A 全段 + B 全段，b 的路线 = B 全段 + A 全段，
        两人总步数都是 lenA+lenB；有交点则同时踩到交点，没交点则同时变成 None。
  卡点：while cur_A 里漏写两个指针前进 → 找不到交点时死循环；
        对齐后两条尾巴等长，会同时走到 None 才正常退出。
  注意：`a != b` 比的是节点对象身份，不是 val（值相同但节点不同不能算交点）。
"""


# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution(object):
    def getIntersectionNode(self, headA, headB):
        """
        :type headA, headB: ListNode
        :rtype: ListNode
        """
        a, b = headA, headB
        while a != b:
            a = headB if a is None else a.next   # A 走完就换到 B 的头
            b = headA if b is None else b.next   # B 走完就换到 A 的头
        return a

                
