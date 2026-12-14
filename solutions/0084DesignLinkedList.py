"""
#707 设计链表 (Design Linked List)
https://leetcode.cn/problems/design-linked-list/
难度：Medium　专题：链表（第 2 题）

题目要求：
  设计一个**单链表**类 MyLinkedList，支持下面 5 个操作（下标从 0 开始）：
    get(index)              返回链表中第 index 个节点的值；下标无效返回 -1
    addAtHead(val)          在链表**最前面**插入一个节点
    addAtTail(val)          在链表**最后面**追加一个节点
    addAtIndex(index, val)  在链表中第 index 个节点**之前**插入；
                            index == 链表长度 → 等价于 addAtTail；
                            index > 链表长度 → 什么都不做（不报错）
    deleteAtIndex(index)    删除第 index 个节点；下标无效什么都不做

示例：
  输入：["MyLinkedList","addAtHead","addAtTail","addAtIndex","get","deleteAtIndex","get"]
       [[], [1], [3], [1, 2], [1], [1], [1]]
  输出：[null, null, null, null, 2, null, 3]
  解释：
    addAtHead(1)        → [1]
    addAtTail(3)        → [1,3]
    addAtIndex(1, 2)    → [1,2,3]     （插在下标 1 之前）
    get(1)              → 2
    deleteAtIndex(1)    → [1,3]
    get(1)              → 3

易错点：
  1. **强烈建议用 dummy 虚拟头节点**（和 #203、#206 同一个技巧）。
     有了 dummy，"在第 index 个之前插入"就统一成"找到第 index-1 个节点"，
     addAtHead 也不再需要特殊处理。
  2. 定位节点时**从 dummy 出发**，走 index 步到达"第 index 个节点的前一个"：
        cur = self.dummy
        for _ in range(index):
            cur = cur.next
     走完 cur 指向的是**第 index-1 个节点**，cur.next 才是第 index 个。
     （这个"差一步"的关系是链表题最容易错的地方）
  3. **每次操作前先判断越界**：
        get / deleteAtIndex：index < 0 or index >= self.size → 直接返回
        addAtIndex：index > self.size → 直接返回
     遍历时也要防 cur 变成 None（用 `if not cur: return` 兜住）
  4. **size 一定要维护**。加减节点时同步 +1 / -1，漏了后面全错。
  5. 插入的标准三步（顺序别乱，先接后断）：
        new_node.next = cur.next      # ① 新节点先接上后面的
        cur.next = new_node           # ② 再把前驱指向新节点
     写反了就断链了。
  6. 删除两步：
        cur.next = cur.next.next      # 前驱直接跳过目标节点
     目标节点没人指向了，Python 会自动回收。
  7. addAtHead / addAtTail 可以直接复用 addAtIndex(0, val) 和 addAtIndex(self.size, val)
  8. __init__ 里别忘了 self.dummy = ListNode() 和 self.size = 0

思路：dummy 虚拟头节点 + size 计数，所有操作都先"走 index 步到前驱" → 单次操作 O(n)

Complexity:
  Time: get / addAtIndex / deleteAtIndex 都是 O(n)（要走 index 步）；
        addAtHead O(1)；addAtTail O(n)（单链表没尾指针）
  Space: O(1) —— 除了节点本身不额外开空间

Submission Log:
  2026-12-14: 首次提交 AC（代码由用户自己写，Claude 只做检查和本地验证）。
      卡点全在"下标差一步"和边界判断上，一共三轮：
      第一轮：size 写成局部变量；for _ in index（整数不可迭代）；addAtTail 的 current 没初始化。
      第二轮：get 越界漏等号 → 改 index >= self.size；get 从 dummy 走 index 步落在前驱上 → 改 index + 1；
             四个方法全漏 size += 1 / -= 1。
      第三轮：addAtIndex 漏越界判断；deleteAtIndex 用 > 应为 >=（index == size 无节点可删）。
      "为什么 addAtIndex 用 > 而 deleteAtIndex 用 >="：插到末尾合法，删第 size 个不合法。
"""


# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class MyLinkedList(object):

    def __init__(self):
        self.dummy = ListNode()
        self.size = 0
    def get(self, index):
        """
        :type index: int
        :rtype: int
        """
        current = self.dummy
        if index < 0 or index >= self.size:
            return -1
        for _ in range(index + 1):
            current = current.next
        return current.val
    def addAtHead(self, val):
        """
        :type val: int
        :rtype: None
        """
        
        new = ListNode(val)
        new.next = self.dummy.next
        self.dummy.next = new
        self.size += 1
    def addAtTail(self, val):
        """
        :type val: int
        :rtype: None
        """
        current = self.dummy
        new = ListNode(val)
        while current.next:
            current = current.next
        current.next = new
        self.size += 1    

    def addAtIndex(self, index, val):
        """
        :type index: int
        :type val: int
        :rtype: None
        """
        if index < 0 or index > self.size:
            return 
        current = self.dummy
        new = ListNode(val)
        for _ in range(index):
            current = current.next
        new.next = current.next
        current.next = new
        self.size += 1
    def deleteAtIndex(self, index):
        """
        :type index: int
        :rtype: None
        """
        if index < 0 or index >= self.size:
            return 
        current = self.dummy
        for _ in range(index):
            current = current.next
        current.next = current.next.next
        self.size -= 1