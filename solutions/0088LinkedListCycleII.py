"""
#142 环形链表 II (Linked List Cycle II)
https://leetcode.cn/problems/linked-list-cycle-ii/
难度：Medium　专题：链表（第 6 题）

题目要求：
  给一个链表的头节点 head，返回链表开始入环的第一个节点。
  如果链表无环，返回 None。题目保证链表中只有一个环；**不允许修改链表**。
  （pos 只用来构造测试数据：表示尾节点连到下标 pos 的位置，-1 表示无环，不传进函数）

示例：
  输入：head = [3,2,0,-4], pos = 1
  输出：返回索引为 1 的节点（值为 2）

  输入：head = [1,2], pos = 0
  输出：返回值为 1 的节点

  输入：head = [1], pos = -1
  输出：None

  约束：节点数 0 ~ 10^4；-10^5 <= Node.val <= 10^5；pos 为 -1 或有效下标
  进阶：空间复杂度 O(1)（不用 set）

易错点：
  1. 先**判断有没有环**：fast 每次走 2 步、slow 每次走 1 步；
     循环条件一定要两层：`while fast and fast.next:`（漏一层在单节点 / 偶数长度链会崩）。
  2. fast、slow 都从 head 出发。fast 追上 slow（`fast == slow`）说明有环，
     但**相遇点不是入口**——入口要再找。
  3. 找入口：一个指针从 **head** 出发，另一个从**相遇点**出发，两个每次都走 1 步，
     再次相遇的节点就是环的入口。
  4. 返回值是**节点对象**（`return slow` / `return None`），不是下标、也不是 `.val`。
  5. 别用 set 存节点（O(n) 空间也能过，但这题进阶要求 O(1)）。
  6. 不要修改节点的 val，也不要把环断开。
  7. 空链表 `head = None` → 直接返回 None。

思路：快慢指针分两步。
     ① 判环：slow 每轮 1 步、fast 每轮 2 步，都从 head 出发；
        fast 撞到空（`while fast and fast.next:` 退出）→ 无环，return None；
        某一轮 fast == slow → 有环，进入第二步。
     ② 找入口：ptr 回到 head，slow 留在相遇点，两个同速每轮 1 步，
        再次相遇的节点就是入环点。

Complexity:
  Time: O(n) —— 判环最多走 n 步，找入口最多再走一圈
  Space: O(1)

Submission Log:
  2026-12-18  AC（力扣提交）
  写法：判环 + 找入口两段，快慢指针，O(n) / O(1)
  关键：
    - 判环循环条件 `while fast and fast.next:`（只写 fast 会在单节点 / 偶数链报 next 错）
    - 相遇点 ≠ 入口：图例 [3,2,0,-4] pos=1 第 3 轮相遇在 -4，入口是 2
    - 找入口：ptr = head，slow 留在相遇点，`while ptr != slow` 同速 1 步，再遇即入口
    - 为什么：a = head→入口，b = 入口→相遇点，c = 相遇点→入口，L = b+c
      相遇时 slow 走 a+b，fast 的 2(a+b) = (a+b) + nL → a = (n-1)L + c
      a 与 c 差整圈 → 两人各走 a 步，同时在入口相遇
    - `while ptr != slow` 不要写成 `ptr.next != slow`（会多走一格）
    - 无环的 `return None` 放在整个 while 外面
  卡点：初看完全没思路；按「① 判环 → ② 找入口」两步讲完，自己写对
"""


# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution(object):
    def detectCycle(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if fast == slow:
                ptr = head
                while ptr != slow:
                    ptr = ptr.next
                    slow = slow.next
                return ptr
        return None
