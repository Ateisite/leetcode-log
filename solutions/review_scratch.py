"""
复习默写 — 白纸写，不看笔记
写完让 Claude 对照

每道题的注释包括：
  1. 题目要求（一句话）
  2. 易错点 / 你之前踩过的坑
复习时看注释回忆，不要看下面的代码。
"""

# === 第1题：反转链表（#206） ===
# 题目：反转单链表，返回新头节点
# 易错点：
#   - 必须先保存 next 再改指针，否则断链
#   - 用 dummy 节点做头插法，最后返回 dummy.next

class ListNode(object):
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next
class Solution(object):
    def reverseList(self,head):
        result = ListNode()
        while head:
            nextnode = head.next
            head.next = result.next
            result.next = head
            head = nextnode
        return result.next

# === 第2题：罗马数字转整数（#13） ===
# 题目：罗马数字字符串 → 整数
# 易错点：
#   - 初始 result 取 s[0] 的值，不是 0
#   - 比较 s[i] 和 s[i+1]，不是 s[i-1]
#   - 最后一位 s[-1] 直接加上，不参与比较
#   - 当前值 < 右边 → 减；否则 加

class Solution(object):
    def romanToInt(self,s):
        roman = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }
        result = 0
        for i in range(len(s)-1):
            if roman[s[i]]>=roman[s[i+1]]:
                result += roman[s[i]]
            else:
                result -= roman[s[i]]
        result = result + roman[s[len(s)-1]]
        return result

# === 第3题：快速幂（#50） ===
# 题目：计算 x^n，n 可能为负数
# 易错点：
#   - 用 abs(n) 做循环，最后再取倒数（不要一开始就 1/x）
#   - m%2==1 时乘到 result，然后 x=x*x, m=m//2
#   - n==0 时返回 1（while 循环不执行，result 初始就是 1）

class Solution(object):
    def myPow(self, x, n):
        result = 1
        m = abs(n)
        while m>0:
            if m%2 == 1:
                result *= x
            x *= x
            m = m // 2
        return result if n > 0 else 1/result

# === 第4题：两数相加（#2） ===
# 题目：两个逆序链表表示的数相加，返回和的链表
# 易错点：
#   - total = v1 + v2 + carry（用 carry，不是上一轮的 total！）
#   - current.next = ListNode(...)，不是 current = ListNode(...)
#   - 提交时删掉自定义 ListNode 类，LeetCode 自带
#   - 长度不等用 val if node else 0

class Solution(object):
    def addTwoNumbers(self,l1,l2):
        dummy = ListNode()
        current = dummy
        carry = 0
        total = 0
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            total = v1 + v2 + carry
            carry = total //10
            current.next = ListNode(total%10)
            current = current.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        return dummy.next

# === 第5题：合并有序链表（#21） ===
# 题目：合并两个升序链表为一个升序链表
# 易错点：
#   - while 条件用 and（两个都不空才比较）
#   - 循环结束后拼接剩余：current.next = list1 if list1 else list2
#   - 链表不能用索引，用 node.val 和 node.next

class Solution(object):
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode()
        current = dummy
        while list1 and list2:
            if list1.val<=list2.val:
                current.next = list1
                list1 = list1.next
                current = current.next
            else:
                current.next = list2
                list2 = list2.next
                current = current.next
        current.next = list1 if list1 else list2
        return dummy.next

# === 第6题：两数相加II（#445） ===
# 题目：两个正序链表（高位在前）表示的数相加
# 易错点：
#   - 思路：反转 → 相加（同#2）→ 再反转
#   - addTwoNumbers1 中：current.next = ListNode(...)，不是 current = ListNode(...)
#   - 提交时删掉自定义 ListNode 类

class Solution(object):
    def reverseList(self, head):
        dummy = ListNode()
        while head:
            next_node = head.next
            head.next = dummy.next
            dummy.next = head
            head = next_node
        return dummy.next
    def addTwoNumbers1(self, l1, l2):
        dummy = ListNode()
        current = dummy
        carry = 0
        total = 0
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            total =v1+v2+carry
            current.next = ListNode(total%10)
            carry = total//10
            current = current.next
            if l1:l1 = l1.next
            if l2: l2 = l2.next
        return dummy.next
    def addTwoNumbers(self, l1, l2):
        result = 0
        l1 = self.reverseList(l1)
        l2 = self.reverseList(l2)
        result = self.reverseList(self.addTwoNumbers1(l1,l2))
        return result

# === 第7题：二叉树前序遍历（#144） ===
# 题目：根→左→右，返回节点值列表
# 易错点：
#   - 嵌套函数共享外层 result 列表
#   - append 在递归左、右之间（最前面）
#   - 基准：if not node: return

class Solution(object):
    def preorderTraversal(self, root):
        result  = []
        def dfs(node):
            if not node:
                return
            result.append(node.val)
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return result

# === 第8题：二叉树后序遍历（#145） ===
# 题目：左→右→根，返回节点值列表
# 易错点：
#   - append 在最后（递归左、右之后）
#   - 嵌套函数不要加 self

class Solution(object):
    def postorderTraversal(self,root):
        result = []
        def dfs(node):
            if not node:
                return
            dfs(node.left)
            dfs(node.right)
            result.append(node.val)
        dfs(root)
        return result

# === 第9题：快速幂（#50） ===
# 题目：计算 x^n，n 可能为负数
# 易错点：
#   - 用 abs(n) 做循环，最后再取倒数
#   - m%2==1 时乘到 result

class Solution(object):
    def myPow(self,x,n):
        result = 1
        m = abs(n)
        while m > 0:
            if m % 2 ==1:
                result *= x
            x *= x
            m = m // 2
        return result if n > 0 else 1/result

# === 第10题：两数相加（#2） ===
# 题目：两个逆序链表相加，返回和的链表
# 易错点：
#   - total = v1 + v2 + carry（用 carry，不是上一轮的 total）
#   - current.next = ListNode(...)，不是 current = ListNode(...)

class Solution(object):
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode()
        current = dummy
        carry = 0
        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            total = v1 + v2 + carry
            current.next = ListNode(total%10)
            carry = total // 10
            current = current.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        return dummy.next

# === 第11题：二叉树层序遍历（#102） ===
# 题目：从上到下、从左到右，按层返回节点值（二维列表）
# 易错点：
#   - from collections import deque
#   - deque([root]) 要加中括号
#   - size = len(queue) 在 for 外记录
#   - popleft() 不是 pop()
#   - 空树返回 []
from collections import deque
class Solution(object):
    def levelOrder(self, root):
        result = []
        if not root:
            return result
        queue = deque()
        queue.append(root)

        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
        return result
        

# === 第12题：二叉树右视图（#199） ===
# 题目：站在二叉树右边看，能看到的节点值（从上到下）
# 易错点：
#   - 层序遍历每层取 level[-1]
#   - 空树返回 []


from collections import deque
class Solution(object):
    def levelOrder(self, root):
        result = []
        if not root:
            return result
        queue = deque()
        queue.append(root)

        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level[-1])
        return result

# === 第13题：二叉树层序遍历II（#107） ===
# 题目：层序遍历，结果从下到上
# 易错点：
#   - 方法名是 levelOrderBottom
#   - result.reverse() 返回 None，要先调用再 return
from collections import deque
class Solution(object):
    def levelOrderBottom(self, root):
        result = []
        if not root:
            return result
        queue = deque()
        queue.append(root)

        while queue:
            level =[]
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
        result.reverse()
        return result

# === 第14题：二叉树层平均值（#637） ===
# 题目：给定二叉树，返回每层节点值的平均值（列表）
# 示例：[3,9,20,null,null,15,7] → [3, 14.5, 11]
# 易错点：
#   - popleft() 别忘括号
#   - 除以 len(level) 不是 len(queue)
#   - average 放在 for 循环外面，和 result.append 同级
#   - Python 2 整数除法问题（选 Python 3 提交）
from collections import deque
class Solution(object):
    def averageOfLevels(self, root):
        result = []
        if not root:
            return result
        queue = deque()
        queue.append(root)

        while queue:
            level =[]
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            average = sum(level)/len(level)
            result.append(average)
        return result

# === 第15题：N叉树层序遍历（#429） ===
# 题目：N叉树按层返回节点值
# 易错点：
#   - 用 for child in node.children，不是 left/right
#   - 空树返回 []
from collections import deque
class Solution(object):
    def levelOrder(self, root):
        result = []
        if not root:
            return result
        queue = deque()
        queue.append(root)
        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                for child in node.children:
                    queue.append(child)
            result.append(level)
        return result

# === 第16题：每行最大值（#515） ===
# 题目：每层节点中的最大值
# 易错点：
#   - max(level) 取最大值
#   - 空树返回 []
from collections import deque
class Solution(object):
    def largestValues(self, root):
        result = []
        if not root:
            return result
        queue = deque()
        queue.append(root)

        while queue:
            level =[]
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(max(level))
        return result

# === 第17题：填充next指针（#116） ===
# 题目：完美二叉树，每个节点的 next 指向同层右边的节点
# 易错点：
#   - level 存节点，不是值（level.append(node)）
#   - 
#   - 返回 root，不是 result
from collections import deque
class Solution(object):
    def connect(self, root):
        
        if not root:
            return root
        queue = deque()
        queue.append(root)

        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            for i in range(len(level)-1):
                level[i].next = level[i+1]
        return root

# === 第18题：二叉树层序遍历（#102） ===
# 题目：从上到下、从左到右，按层返回节点值（二维列表）
# 易错点：
#   - deque([root]) 要加中括号
#   - size = len(queue) 在 for 外记录
#   - popleft() 不是 pop()
#   - 空树返回 []
from collections import deque
class Solution(object):
    def levelOrder(self, root):
        result = []
        if not root:
            return result
        queue = deque()
        queue.append(root)

        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
        return result

# === 第19题：填充next指针II（#117） ===
# 题目：普通二叉树，每个节点的 next 指向同层右边的节点
# 易错点：
#   - 同 #116，level 存节点不是值
#   - 返回 root
from collections import deque
class Solution(object):
    def connect(self, root):
        
        if not root:
            return root
        queue = deque()
        queue.append(root)

        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            for i in range(len(level)-1):
                level[i].next = level[i+1]
        return root


# === 第20题：二叉树右视图（#199） ===
# 题目：站在二叉树右边看，能看到的节点值（从上到下）
# 易错点：
#   - 层序遍历每层取 level[-1]
#   - 空树返回 []
from collections import deque
class Solution(object):
    def rightSideView(self, root):
        result = []
        if not root:
            return result
        queue = deque()
        queue.append(root)

        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level[-1])
        return result

# === 第21题：二叉树最大深度（#104） ===
# 题目：二叉树的最大深度（根到最远叶子）
# 易错点：
#   - 递归：max(左, 右) + 1
#   - 基准：if not root: return 0

class Solution(object):
    def maxDepth(self, root):
        if not root:
            return 0
        return max(self.maxDepth(root.left),self.maxDepth(root.right))+1

# === 第22题：填充next指针II（#117） ===
# 题目：普通二叉树，每个节点的 next 指向同层右边的节点
# 易错点：
#   - 同 #116，level 存节点不是值
#   - 返回 root
from collections import deque
class Solution(object):
    def connect(self, root):
        if not root:
            return root
        queue = deque()
        queue.append(root)
        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            for i in range(len(level)-1):
                level[i].next = level[i+1]
        return root

# === 第23题：二叉树的最小深度（#111） ===
# 题目：给定二叉树，返回最小深度（根到最近叶子节点的节点数）
# 示例：[3,9,20,null,null,15,7] → 2；[1,null,2] → 2（不能算左边空的0）
# 易错点：
#   - 一边子树为空时，不能算 0，要走另一边！
#   - 先算左右，再判断谁是 0；两边都有才取 min
#   - 只有 not root.left and not root.right 才是叶子

class Solution(object):
    def minDepth(self, root):
        if not root:
            return 0

        left =  self.minDepth(root.left)
        right = self.minDepth(root.right)
        if left == 0:
            return right+1
        if right == 0:
            return left +1
        return min(left,right)+1

# === 第24题：二叉树层平均值（#637） ===
# 题目：给定二叉树，返回每层节点值的平均值（列表）
# 示例：[3,9,20,null,null,15,7] → [3, 14.5, 11]
# 易错点：
#   - popleft() 别忘括号
#   - 除以 len(level) 不是 len(queue)
#   - average 放在 for 循环外面，和 result.append 同级
#   - Python 2 整数除法问题（选 Python 3 提交）
from collections import deque
class Solution(object):
    def averageOfLevels(self, root):
        result = []
        if not root:
            return result
        queue=deque()
        queue.append(root)
        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            average = sum(level)/len(level)
            result.append(average)
        return result

# === 第25题：翻转二叉树（#226） ===
# 题目：给定二叉树，翻转它（每个节点的左右子树互换）
# 示例：[4,2,7,1,3,6,9] → [4,7,2,9,6,3,1]
# 易错点：
#   - 交换的是左右子树，不是节点的值
#   - root.left, root.right = root.right, root.left 一行搞定
#   - 递归：先交换再递归，或先递归再交换都行
#   - 空树返回 None

class Solution(object):
    def invertTree(self, root):
        def reverse(root):
            if not root:
                return root
            root.left,root.right = root.right,root.left
            reverse(root.left)
            reverse(root.right)
        reverse(root)
        return root

# === 第26题：二叉树最大深度（#104） ===
# 题目：给定二叉树，返回最大深度（根到最远叶子节点的节点数）
# 示例：[3,9,20,null,null,15,7] → 3
# 易错点：
#   - 基准：if not root: return 0
#   - 递归：return max(左, 右) + 1
#   - 返回的是 root，不是 result
class Solution(object):
    def maxDepth(self, root):
        # 在这里默写
        if not root:
            return 0
        return max(self.maxDepth(root.left),self.maxDepth(root.right))+1

# === 第27题：对称二叉树（#101） ===
# 题目：判断二叉树是否镜像对称
# 示例：[1,2,2,3,4,4,3] → True；[1,2,2,null,3,null,3] → False
# 易错点：
#   - 辅助函数 compare(left, right) 比较两个子树
#   - 左的左 vs 右的右，左的右 vs 右的左
#   - 两个都空→True，一个空→False，值不等→False
class Solution(object):
    def isSymmetric(self, root):
        def compare(left,right):
            if not left and not right:
                return True
            if not left or not right:
                return False
            if left.val != right.val:
                return False
            return compare(left.left,right.right) and compare(left.right,right.left)
        return compare(root.left,root.right)

# === 第28题：二叉树最小深度（#111） ===
# 题目：给定二叉树，返回最小深度（根到最近叶子节点的节点数）
# 示例：[3,9,20,null,null,15,7] → 2；[1,null,2] → 2（不能算左边空的0）
# 易错点：
#   - 一边子树为空时，不能算 0，要走另一边！
#   - 先算左右，再判断谁是 0；两边都有才取 min
#   - 只有 not root.left and not root.right 才是叶子
class Solution(object):
    def minDepth(self, root):
        if not root:
            return 0
        left = self.minDepth(root.left)
        right = self.minDepth(root.right)
        if not left:
            return right+1
        if not right:
            return left + 1
        if left and right:
            return min(right,left)+1

# === 第29题：完全二叉树节点数（#222） ===
# 题目：给定完全二叉树，返回节点个数
# 示例：[1,2,3,4,5,6] → 6
# 易错点：
#   - 求最左深度（一直往左）和最右深度（一直往右）
#   - 相等 → 满二叉树，返回 2^h - 1
#   - 不等 → 递归 1 + 左 + 右
class Solution(object):
    def countNodes(self, root):
        if not root:
            return 0
        node = root
        depth_left = 0
        while node:            
            depth_left +=1
            node = node.left

        node = root
        depth_right = 0
        while node:      
            
            depth_right +=1
            node = node.right

        if depth_left==depth_right:
            return 2**depth_left-1

        return self.countNodes(root.left)+self.countNodes(root.right)+1
        
            

# === 第30题：翻转二叉树（#226） ===
# 题目：给定二叉树，翻转它（每个节点的左右子树互换）
# 示例：[4,2,7,1,3,6,9] → [4,7,2,9,6,3,1]
# 易错点：
#   - 交换的是左右子树，不是节点的值
#   - root.left, root.right = root.right, root.left 一行搞定
#   - 递归：先交换再递归，或先递归再交换都行
#   - 空树返回 None
class Solution(object):
    def invertTree(self, root):
        if not root:
            return None
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root

# === 第31题：平衡二叉树（#110） ===
# 题目：判断二叉树是否平衡（每个节点左右高度差≤1）
# 示例：[3,9,20,null,null,15,7] → True
# 易错点：
#   - check返回高度，不平衡返回-1
#   - 空树返回0（不是True/False）
#   - 主函数判断 check(root) != -1
class Solution(object):
    def isBalanced(self, root):
        def check(root):
            if not root:
                return 0
            left = check(root.left)
            right = check(root.right)
            if left == -1 or right == -1:
                return -1
            if abs(left-right) > 1:
                return -1
            else:
                return max(left,right)+1
        return check(root) != -1

# === 第32题：对称二叉树（#101） ===
# 题目：判断二叉树是否镜像对称
# 示例：[1,2,2,3,4,4,3] → True；[1,2,2,null,3,null,3] → False
# 易错点：
#   - 辅助函数 compare(left, right) 比较两个子树
#   - 左的左 vs 右的右，左的右 vs 右的左
#   - 两个都空→True，一个空→False，值不等→False
class Solution(object):
    def isSymmetric(self, root):
        def compare(left,right):
            if not left and not right:
                return True
            elif left or right:
                return False
            elif left.val != right.val:
                return False
            return compare(left.left,right.right) and compare(left.right,right.left)
        return compare(root.left,root.right)

# === 第33题：二叉树所有路径（#257） ===
# 题目：返回所有从根到叶子的路径，用"->"连接
# 示例：[1,2,3,null,5] → ["1->2->5", "1->3"]
# 易错点：
#   - 回溯：append → 递归 → pop
#   - 叶子节点用 "->".join(path) 记录
#   - 空树返回空列表
class Solution(object):
    def binaryTreePaths(self, root):
        result = []
        def dfs(node,path):
            if not node:
                return
            path.append(str(node.val))
            if not node.left and not node.right:
                result.append("->".join(path))
            dfs(node.left,path)
            dfs(node.right,path)

            path.pop()
        dfs(root,[])
        return result

# === 第34题：完全二叉树节点数（#222） ===
# 题目：给定完全二叉树，返回节点个数
# 示例：[1,2,3,4,5,6] → 6
# 易错点：
#   - 求最左深度（一直往左）和最右深度（一直往右）
#   - 相等 → 满二叉树，返回 2^h - 1
#   - 不等 → 递归 1 + 左 + 右
class Solution(object):
    def countNodes(self, root):
        if not root:
            return 0

        node = root
        left_depth = 0
        while node:
            left_depth += 1
            node = node.left

        node = root
        right_depth = 0
        while node:
            right_depth += 1
            node = node.right

        if left_depth == right_depth:
            return 2**left_depth - 1

        return self.countNodes(root.left)+self.countNodes(root.right)+1

# === 第35题：左叶子之和（#404） ===
# 题目：返回所有左叶子节点的值之和
# 示例：[3,9,20,null,null,15,7] → 24（9+15）
# 易错点：
#   - 左叶子 = 是父节点的左孩子 + 是叶子（没子节点）
#   - 用 is_left 参数标记是否是左孩子
#   - 根节点不是任何节点的左孩子，传 False
class Solution(object):
    def sumOfLeftLeaves(self, root):
        def dfs(node,is_left):
            if not node:
                return 0
            if is_left and not node.left and not node.right:
                return node.val
            return dfs(node.left,True) + dfs(node.right,False)
        return dfs(root,False)

# === 第36题：平衡二叉树（#110） ===
# 题目：判断二叉树是否平衡（每个节点左右高度差≤1）
# 示例：[3,9,20,null,null,15,7] → True
# 易错点：
#   - check返回高度，不平衡返回-1
#   - 空树返回0（不是True/False）
#   - 主函数判断 check(root) != -1
class Solution(object):
    def isBalanced(self, root):
        def check(node):
            if not node:
                return 0
            left = check(node.left)
            right = check(node.right)

            if left == -1 or right ==-1:
                return -1
            if abs(left-right)>1:
                return -1
            return max(left,right)+1
        return check(root) != -1

# === 第37题：找树左下角值（#513） ===
# 题目：找到二叉树最后一层最左边的节点值
# 示例：[2,1,3] → 1；[1,2,3,4,null,5,6,null,null,7] → 7
# 易错点：
#   - BFS层序遍历，每层第一个节点(i==0)就是最左边
#   - 别忘了把子节点加入队列
#   - 最后一层循环结束时的result就是答案
from collections import deque
class Solution(object):
    def findBottomLeftValue(self, root):
        result = []
        if not root:
            return result
        queue = deque()
        queue.append(root)

        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level[0])
        return result[-1]

# === 第38题：二叉树所有路径（#257） ===
# 题目：返回所有从根到叶子的路径，用"->"连接
# 示例：[1,2,3,null,5] → ["1->2->5", "1->3"]
# 易错点：
#   - 回溯：append → 递归 → pop
#   - 叶子节点用 "->".join(path) 记录
#   - 空树返回空列表
class Solution(object):
    def binaryTreePaths(self, root):
        result = []
        def dfs(node,path):
            if not node:
                return             
            path.append(str(node.val))
            if not node.left and not node.right:
                result.append("->".join(path))
            dfs(node.left,path)
            dfs(node.right,path)

            path.pop()
        dfs(root,[])
        return result

# === 第39题：从前序与中序遍历构造二叉树（#105） ===
# 题目：给前序 preorder 和中序 inorder，构造二叉树返回根
# 示例：preorder=[3,9,20,15,7], inorder=[9,3,15,20,7] → [3,9,20,null,null,15,7]
# 易错点：
#   - 前序第一个 = 根
#   - inorder.index(根) = 左子树节点个数 idx
#   - 前序：preorder[1:idx+1] / preorder[idx+1:]
#   - 中序：inorder[:idx] / inorder[idx+1:]
#   - 空数组返回 None
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def buildTree(self, preorder, inorder):
        if not preorder:
            return None
        root_val = preorder[0]
        root = TreeNode(root_val)

        idx = inorder.index(root_val)

        left_pre = preorder[1:idx+1]
        right_pre = preorder[idx+1:]
        left_in = inorder[0:idx]
        right_in = inorder[idx+1:]

        root.left = self.buildTree(left_pre,left_in)
        root.right = self.buildTree(right_pre,right_in)

        return root




# === 第40题：路径总和（#112） ===
# 题目：判断是否存在根到叶子的路径，节点和等于 targetSum
# 示例：[5,4,8,11,null,13,4,7,2,null,null,null,1], target=22 → True
# 易错点：
#   - 必须到叶子节点才算
#   - 回溯：append 和 pop 必须成对，叶子 return 前也要 pop
#   - 返回 left or right
class Solution(object):
    def hasPathSum(self, root, targetSum):
        if not root:
            return False
        def dfs(node,path):
            if not node:
                return False
            path.append(node.val)
            if not node.left and not node.right:
                res = (sum(path) == targetSum)
                path.pop()
                return res

            left = dfs(node.left,path)
            right = dfs(node.right,path)
            path.pop()
            return left or right

        return dfs(root,[])

# === 第41题：从中序与后序遍历构造二叉树（#106） ===
# 题目：给中序 inorder 和后序 postorder，构造二叉树返回根
# 示例：inorder=[9,3,15,20,7], postorder=[9,15,7,20,3] → [3,9,20,null,null,15,7]
# 易错点：
#   - 后序「左→右→根」，最后一个是根
#   - inorder.index(根)=左子树大小 idx
#   - 后序：postorder[:idx] / postorder[idx:-1]（右子树别带根）
#   - 中序：inorder[:idx] / inorder[idx+1:]
class Solution(object):
    def buildTree(self, inorder, postorder):
        if not inorder:
            return None
        root_val = postorder[-1]
        root = TreeNode(root_val)

        idx = inorder.index(root_val)

        left_in = inorder[:idx]
        right_in = inorder[idx+1:]

        left_post = postorder[:idx]
        right_post = postorder[idx:-1]

        root.left = self.buildTree(left_in,left_post)
        root.right = self.buildTree(right_in,right_post)

        return root
# === 第42题：二叉树所有路径（#257） ===
# 题目：返回所有从根到叶子的路径，用"->"连接
# 示例：[1,2,3,null,5] → ["1->2->5", "1->3"]
# 易错点：
#   - 回溯：append → 递归 → pop
#   - 叶子节点用 "->".join(path) 记录
#   - 空树返回空列表
class Solution(object):
    def binaryTreePaths(self, root):
        if not root:
            return []
        result = []
        def dfs(node,path):
            if not node:
                return 
            path.append(str(node.val))
            if not node.left and not node.right:
                result.append("->".join(path))
                
            dfs(node.left,path)
            dfs(node.right,path)
            path.pop()
        dfs(root,[])
        return result

# === 第43题：最大二叉树（#654） ===
# 题目：给不重复数组 nums，最大值当根，左右分别递归构造最大二叉树
# 示例：[3,2,1,6,0,5] → [6,3,5,null,2,0,null,null,1]
# 易错点：
#   - max(nums) 是根，nums.index(max_val) 切两刀
#   - 嵌套函数直接调用，别加 self
#   - 空数组返回 None（内层也要判）
class Solution(object):
    def constructMaximumBinaryTree(self, nums):
        if not nums:
            return None
        def findmax(nums):
            if not nums:
                return None
            root_val = max(nums)
            root = TreeNode(root_val)

            idx = nums.index(root_val)
            left = nums[:idx]
            right = nums[idx+1:]
            root.left = findmax(left)
            root.right = findmax(right)
            return root
        return findmax(nums)

# === 第44题：从前序与中序遍历构造二叉树（#105） ===
# 题目：给前序 preorder 和中序 inorder，构造二叉树返回根
# 示例：preorder=[3,9,20,15,7], inorder=[9,3,15,20,7] → [3,9,20,null,null,15,7]
# 易错点：
#   - 前序第一个 = 根
#   - inorder.index(根) = 左子树节点个数 idx
#   - 前序：preorder[1:idx+1] / preorder[idx+1:]
#   - 中序：inorder[:idx] / inorder[idx+1:]
class Solution(object):
    def buildTree(self, preorder, inorder):
        if not preorder:
            return None
        root_val = preorder[0]
        root = TreeNode(root_val)
        idx = inorder.index(root_val)

        left_pre = preorder[1:idx+1]
        right_pre = preorder[idx+1:]
        left_in = inorder[0:idx]
        right_in = inorder[idx+1:]

        root.left = self.buildTree(left_pre,left_in)
        root.right = self.buildTree(right_pre,right_in)

        return root

# === 第45题：合并二叉树（#617） ===
# 题目：两棵二叉树合并，重叠的节点值相加
# 示例：root1=[1,3,2,5], root2=[2,1,3,null,4,null,7] → [3,4,5,5,4,null,7]
# 易错点：
#   - 都空 → None
#   - 只一边有 → 直接返回那一边（不用新建）
#   - 都有 → 新建节点，值相加，递归左右
class Solution(object):
    def mergeTrees(self, root1, root2):
        if not root1 and not root2:
            return None
        if not root1:
            return root2
        if not root2:
            return root1
        root = TreeNode(root1.val+root2.val)
        root.left = self.mergeTrees(root1.left,root2.left)
        root.right = self.mergeTrees(root1.right,root2.right)
        return root


# === 第46题：二叉搜索树中的搜索（#700） ===
# 题目：在 BST 中找值为 val 的节点，返回以它为根的子树
# 示例：root=[4,2,7,1,3], val=2 → [2,1,3]
# 易错点：
#   - BST 左小右大：val < root.val 往左，val > root.val 往右
#   - 相等 → 返回该节点；走到空 → 返回 None
#   - 每个分支都要 return
class Solution(object):
    def searchBST(self, root, val):
        if not root:
            return None
        if val == root.val:
            return root
        if val > root.val:
            return self.searchBST(root.right,val)
        if val < root.val:
            return self.searchBST(root.left,val)

# === 第47题：验证二叉搜索树（#98） ===
# 题目：判断一棵二叉树是不是合法 BST
# 示例：[5,1,4,null,null,3,6] → False
# 易错点：
#   - 不能只比当前节点和左右孩子，要传上下界
#   - 左孩子上界收紧成 node.val，右孩子下界收紧成 node.val
#   - 初始边界用 float('-inf') / float('inf')
class Solution(object):
    def isValidBST(self, root):
        if not root:
            return True
        def check(node,low,high):
            if not node:
                return True
            if node.val > high or node.val < low:
                return False
            return check(node.left,low,node.val) and check(node.right,node.val,high)
        return check(root,float('-inf'),float('inf'))

# === 第48题：路径总和（#112） ===
# 题目：判断是否存在根到叶子的路径，节点和等于 targetSum
# 示例：[5,4,8,11,null,13,4,7,2,null,null,null,1], target=22 → True
# 易错点：
#   - 必须到叶子节点才算
#   - 回溯：append 和 pop 必须成对，叶子 return 前也要 pop
#   - 返回 left or right
class Solution(object):
    def hasPathSum(self, root, targetSum):
        if not root:
            return False
        def dfs(node,path):
            if not node:
                return False
            path.append(node.val)
            
            if not node.left and not node.right:                
                res = sum(path) == targetSum
                path.pop()
                return res
            left = dfs(node.left,path)
            right = dfs(node.right,path)
            path.pop()
            return  left or right

        return dfs(root,[])

# === 第49题：二叉搜索树的最小绝对差（#530） ===
# 题目：返回 BST 任意两节点值之差的最小绝对值
# 示例：[4,2,6,1,3] → 1
# 易错点：
#   - BST 中序遍历是递增的 → 最小差一定在相邻节点之间
#   - 用共享列表收集，别在函数里新建列表
#   - 用单独变量存最小差，别覆盖列表
class Solution(object):
    def getMinimumDifference(self, root):
        if not root:
            return 0
        result = []
        def inorder(node):
            if not node:
                return
            inorder(node.left)
            result.append(node.val)
            inorder(node.right)
        diff = float('inf')
        inorder(root)
        for i in range(len(result)-1):
            diff = min(diff,result[i+1]-result[i])
        return diff


# === 第50题：合并二叉树（#617） ===
# 题目：两棵二叉树合并，重叠的节点值相加
# 示例：root1=[1,3,2,5], root2=[2,1,3,null,4,null,7] → [3,4,5,5,4,null,7]
# 易错点：
#   - 都空 → None
#   - 只一边有 → 直接返回那一边（不用新建）
#   - 都有 → 新建节点，值相加，递归左右
class Solution(object):
    def mergeTrees(self, root1, root2):
        if not root1 and not root2:
            return None
        if not root1:return root2
        if not root2:return root1
        root = TreeNode(root1.val + root2.val)
        root.left = self.mergeTrees(root1.left,root2.left)
        root.right = self.mergeTrees(root1.right,root2.right)
        return root

# === 第51题：二叉搜索树中的众数（#501） ===
# 题目：给有重复值的 BST，返回所有众数（出现次数最多的值）
# 示例：[1,null,2,2] → [2]
# 易错点：
#   - 中序遍历收集所有值，用 Counter 统计
#   - 返回所有「次数 == 最大次数」的值
#   - 别忘了 import: from collections import Counter
from collections import Counter
class Solution(object):
    def findMode(self, root):
        # 在这里默写
        if not root:
            return []
        result = []
        def inorder(node):
           if not node:
               return
           inorder(node.left)
           result.append(node.val)
           inorder(node.right)
        inorder(root)
        answer = []
        res = Counter(result)
        max_count = max(res.values())
        for k,v in res.items():
            if v == max_count:
                answer.append(k)
        return answer

        
         

# === 第52题：验证二叉搜索树（#98） ===
# 题目：判断一棵二叉树是不是合法 BST
# 示例：[5,1,4,null,null,3,6] → False
# 易错点：
#   - 不能只比当前节点和左右孩子，要传上下界
#   - 左孩子上界收紧成 node.val，右孩子下界收紧成 node.val
#   - 初始边界用 float('-inf') / float('inf')
class Solution(object):
    def isValidBST(self, root):
        if not root:
            return True
        def check(node,low,high):
            if not node:
                return True
            if not (low < node.val < high):
                return False
            left = check(node.left,low,node.val)
            right = check(node.right,node.val,high)
            return left and right
        return check(root,float('-inf'),float('inf'))

# === 第53题：二叉树的最近公共祖先（#236） ===
# 题目：给节点 p、q，找它们的最近公共祖先（LCA）
# 示例：root=[3,5,1,6,2,0,8,null,null,7,4], p=5, q=1 → 3
# 易错点：
#   - 基准：空 或 当前节点是 p/q → 返回当前节点
#   - 左右都非空 → 当前节点就是 LCA
#   - 只有一边非空 → 把那一边传上去
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        if not root or root == p or root == q:
            return root
        left = self.lowestCommonAncestor(root.left,p,q)
        right = self.lowestCommonAncestor(root.right,p,q)
        if left and right:
            return root
        return left if left else right
        

# === 第54题：二叉搜索树中的搜索（#700） ===
# 题目：在 BST 中找值为 val 的节点，返回以它为根的子树
# 示例：root=[4,2,7,1,3], val=2 → [2,1,3]
# 易错点：
#   - BST 左小右大：val < root.val 往左，val > root.val 往右
#   - 相等 → 返回该节点；走到空 → 返回 None
#   - 每个分支都要 return，参数别漏 val
class Solution(object):
    def searchBST(self, root, val):
        if not root or root.val == val:
            return root
        if val > root.val:
           return self.searchBST(root.right,val)
        elif val < root.val:
           return self.searchBST(root.left,val)

# === 第55题：二叉搜索树的最近公共祖先（#235） ===
# 题目：给 BST 和节点 p、q，找最近公共祖先
# 示例：root=[6,2,8,0,4,7,9,null,null,3,5], p=2, q=8 → 6
# 易错点：
#   - p、q 是节点，比较用 p.val / q.val
#   - 都小于 root → 往左；都大于 root → 往右
#   - 否则（分居两侧）→ root 就是 LCA
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        if not root or root == p or root == q:
            return root
        if root.val > p.val and root.val > q.val:
            return self.lowestCommonAncestor(root.left,p,q)
        if root.val < p.val and root.val < q.val:
            return self.lowestCommonAncestor(root.right,p,q)
        return root
        

# === 第56题：二叉搜索树中的众数（#501） ===
# 题目：给有重复值的 BST，返回所有众数
# 示例：[1,null,2,2] → [2]
# 易错点：
#   - 中序遍历收集所有值，用 Counter 统计
#   - 返回所有「次数 == 最大次数」的值
#   - 别忘了 from collections import Counter
from collections import Counter
class Solution(object):
    def findMode(self, root):
        if not root:
            return []
        vals = []
        def inorder(root):
            if not root:
                return
            inorder(root.left)
            vals.append(root.val)
            inorder(root.right)
        inorder(root)
        result = Counter(vals)
        max_val = max(result.values())
        res = []
        for k,v in result.items():
            if v==max_val:
                res.append(k)
        return res

# === 第57题：二叉搜索树中的插入操作（#701） ===
# 题目：往 BST 插入一个值，返回根节点
# 示例：root=[4,2,7,1,3], val=5 → [4,2,7,1,3,5]
# 易错点：
#   - 空节点 = 插入位置 → 新建节点返回
#   - val < root.val 往左，> 往右
#   - 递归结果必须接回 root.left / root.right
class Solution(object):
    def insertIntoBST(self, root, val):
        if not root:
            return TreeNode(val)
        if root.val > val:
            root.left = self.insertIntoBST(root.left,val)
        if root.val < val:
            root.right = self.insertIntoBST(root.right,val)
        return root

# === 第58题：二叉树的最近公共祖先（#236） ===
# 题目：给节点 p、q，找它们的最近公共祖先（LCA）
# 示例：root=[3,5,1,6,2,0,8,null,null,7,4], p=5, q=1 → 3
# 易错点：
#   - 基准：空 或 当前节点是 p/q → 返回当前节点
#   - 左右都非空 → 当前节点就是 LCA
#   - 只有一边非空 → 把那一边传上去
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        if not root or root == p or root == q:
            return root
        left = self.lowestCommonAncestor(root.left,p,q)
        right = self.lowestCommonAncestor(root.right,p,q)
        if left and right:
            return root
        return left if left else right

# === 第59题：删除二叉搜索树中的节点（#450） ===
# 题目：删掉 BST 中值为 key 的节点，返回根节点
# 示例：root=[5,3,6,2,4,null,7], key=3 → [5,4,6,2,null,null,7]
# 易错点：
#   - 5种情况：没找到/叶子/只有右/只有左/两个都有
#   - 两个都有：右子树最小值（一直往左）覆盖当前值，再递归删它
#   - 递归结果接回 root.left/right，最后 return root
class Solution(object):
    def deleteNode(self, root, key):
        # 在这里默写
        pass

# === 第60题：二叉搜索树的最近公共祖先（#235） ===
# 题目：给 BST 和节点 p、q，找最近公共祖先
# 示例：root=[6,2,8,0,4,7,9,null,null,3,5], p=2, q=8 → 6
# 易错点：
#   - p、q 是节点，比较用 p.val / q.val
#   - 都小于 root → 往左；都大于 root → 往右
#   - 否则（分居两侧）→ root 就是 LCA
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        # 在这里默写
        pass

# === 第61题：修剪二叉搜索树（#669） ===
# 题目：修剪 BST，使所有节点值都在 [low, high] 内
# 示例：root=[1,0,2], low=1, high=2 → [1,null,2]
# 易错点：
#   - 根<low → 左子树全<low，扔左看右
#   - 根>high → 右子树全>high，扔右看左
#   - 在范围内 → 保留根，递归修剪左右
#   - 空树返回 None（不是[]）
class Solution(object):
    def trimBST(self, root, low, high):
        # 在这里默写
        pass

# === 第62题：二叉搜索树中的插入操作（#701） ===
# 题目：往 BST 插入一个值，返回根节点
# 示例：root=[4,2,7,1,3], val=5 → [4,2,7,1,3,5]
# 易错点：
#   - 空节点 = 插入位置 → 新建节点返回
#   - val < root.val 往左，> 往右
#   - 递归结果必须接回 root.left / root.right
class Solution(object):
    def insertIntoBST(self, root, val):
        # 在这里默写
        pass

# === 第63题：将有序数组转换为二叉搜索树（#108） ===
# 题目：升序数组转高度平衡的 BST
# 示例：nums=[-10,-3,0,5,9] → [0,-3,9,-10,null,5]
# 易错点：
#   - mid = len(nums) // 2，中间元素当根
#   - nums[:mid] 给左子树，nums[mid+1:] 给右子树
#   - 空数组返回 None
class Solution(object):
    def sortedArrayToBST(self, nums):
        # 在这里默写
        pass

# === 第64题：删除二叉搜索树中的节点（#450） ===
# 题目：删掉 BST 中值为 key 的节点，返回根节点
# 示例：root=[5,3,6,2,4,null,7], key=3 → [5,4,6,2,null,null,7]
# 易错点：
#   - 5种情况：没找到/叶子/只有右/只有左/两个都有
#   - 两个都有：右子树最小值（一直往左）覆盖当前值，再递归删它
#   - 递归结果接回 root.left/right，最后 return root
class Solution(object):
    def deleteNode(self, root, key):
        # 在这里默写
        pass

# === 第65题：把二叉搜索树转换为累加树（#538） ===
# 题目：每个节点变成「原树中所有≥它的值之和」
# 示例：root=[4,1,6,0,2,5,7] → [30,36,21,...]
# 易错点：
#   - 反中序（右→根→左）从大到小访问
#   - total 边走边累加，走到节点 total 就是答案，直接赋值
#   - 递归里改外层 total 要 nonlocal
class Solution(object):
    def convertBST(self, root):
        # 在这里默写
        pass

# === 第66题：二叉树的最近公共祖先（#236） ===
# 题目：给节点 p、q，找它们的最近公共祖先（LCA）
# 示例：root=[3,5,1,6,2,0,8,null,null,7,4], p=5, q=1 → 3
# 易错点：
#   - 基准：空 或 当前节点是 p/q → 返回当前节点
#   - 左右都非空 → 当前节点就是 LCA
#   - 只有一边非空 → 把那一边传上去
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        # 在这里默写
        pass

# === 第67题：两数之和（#1） ===
# 题目：找两个数相加等于 target，返回它们的下标
# 示例：nums=[2,7,11,15], target=9 → [0,1]
# 易错点：
#   - 哈希表存「值→下标」，查 target-num 在不在
#   - 先查后存（防止自己+自己）
#   - enumerate 同时拿下标和值
#   - 最后兜底 return []
class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []

# === 第68题：把二叉搜索树转换为累加树（#538） ===
# 题目：每个节点变成「原树中所有≥它的值之和」
# 示例：root=[4,1,6,0,2,5,7] → [30,36,21,...]
# 易错点：
#   - 反中序（右→根→左）从大到小访问
#   - total 边走边累加，走到节点 total 就是答案，直接赋值
#   - 递归里改外层 total 要 nonlocal
class Solution(object):
    def convertBST(self, root):
        total = 0

        def dfs(node):
            nonlocal total
            if not node:
                return
            dfs(node.right)
            total += node.val
            node.val = total
            dfs(node.left)
        dfs(root)
        return root

# === 第69题：两个数组的交集（#349） ===
# 题目：返回两数组的交集（去重）
# 示例：nums1=[1,2,2,1], nums2=[2,2] → [2]
# 易错点：
#   - 列表要先转 set 才能用 &（列表不支持 &）
#   - 结果转回 list
class Solution(object):
    def intersection(self, nums1, nums2):
        return list(set(nums1) & set(nums2))

# === 第70题：从中序与后序遍历构造二叉树（#106） ===
# 题目：给中序 inorder 和后序 postorder，构造二叉树返回根
# 示例：inorder=[9,3,15,20,7], postorder=[9,15,7,20,3] → [3,9,20,null,null,15,7]
# 易错点：
#   - 后序「左→右→根」，最后一个是根
#   - inorder.index(根)=左子树大小 idx
#   - 后序：postorder[:idx] / postorder[idx:-1]（右子树别带根）
#   - 中序：inorder[:idx] / inorder[idx+1:]
class Solution(object):
    def buildTree(self, inorder, postorder):
        if not inorder:
            return None
        root_val = postorder[-1]
        root = TreeNode(root_val)
        idx = inorder.index(root_val)
        left_in = inorder[:idx]
        right_in = inorder[idx+1:]
        left_post = postorder[:idx]
        right_post = postorder[idx:-1]
        root.left = self.buildTree(left_in,left_post)
        root.right = self.buildTree(right_in,right_post)
        return root

# === 第71题：快乐数（#202） ===
# 题目：各位平方和不断替换，变到1返回True，无限循环返回False
# 示例：n=19 → 82 → 68 → 100 → 1 → True
# 易错点：
#   - 各位平方和：sum(int(d) ** 2 for d in str(n))
#   - set 记录见过的数，重复出现 = 陷入循环 → False
class Solution(object):
    def isHappy(self, n):
        seen = set()
        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            n = sum(int(d) ** 2 for d in str(n))
        return True

# === 第72题：删除二叉搜索树中的节点（#450） ===
# 题目：删掉 BST 中值为 key 的节点，返回根节点
# 示例：root=[5,3,6,2,4,null,7], key=3 → [5,4,6,2,null,null,7]
# 易错点：
#   - 5种情况：没找到/叶子/只有右/只有左/两个都有
#   - 两个都有：右子树最小值（一直往左）覆盖当前值，再递归删它
#   - 递归结果接回 root.left/right，最后 return root
class Solution(object):
    def deleteNode(self, root, key):
        if not root:
            return None
        if root.val == key:
            if not root.left and not root.right:
                return None
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            min_node = root.right
            while min_node.left:
                min_node = min_node.left
            root.val = min_node.val
            root.right = self.deleteNode(root.right, min_node.val)
            return root
        if root.val < key:
            root.right = self.deleteNode(root.right, key)
        else:
            root.left = self.deleteNode(root.left, key)
        return root

# === 第73题：两个数组的交集（#349） ===
# 题目：返回两数组的交集（去重）
# 示例：nums1=[1,2,2,1], nums2=[2,2] → [2]
# 易错点：
#   - 列表要先转 set 才能用 &（列表不支持 &）
#   - 结果转回 list
class Solution(object):
    def intersection(self, nums1, nums2):
        return list(set(nums1)&set(nums2))

# === 第74题：四数相加 II（#454） ===
# 题目：统计 A[i]+B[j]+C[k]+D[l]=0 的组合数
# 示例：A=[1,2],B=[-2,-1],C=[-1,2],D=[0,2] → 2
# 易错点：
#   - 两两分组：A+B 的和存哈希表（值→次数）
#   - 遍历 C+D，查 -(c+d)，找到加的是次数（不是+1）
#   - count.get(s, 0) + 1 计数套路
class Solution(object):
    def fourSumCount(self, A, B, C, D):
        count = {}
        for a in A:
            for b in B:
                s = a + b
                count[s] = count.get(s,0)+1
        result = 0
        for c in C:
            for d in D:
                target = -(c + d)
                if target in count:
                    result += count[target]
        return result

# === 第75题：赎金信（#383） ===
# 题目：判断 ransomNote 能否由 magazine 里的字符组成（每个只能用一次）
# 示例：ransomNote="aa", magazine="aab" → True；"aa"+"ab" → False
# 易错点：
#   - 统计 magazine 库存：counts[c] = counts.get(c,0)+1
#   - 赎金信每用一个减一，库存<0 → False
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        count = {}
        for c in magazine:
            count[c] = count.get(c,0) + 1

        for c in ransomNote:
            count[c] = count.get(c,0) - 1
            if count[c] < 0:
                return False
        return True

# === 第76题：将有序数组转换为二叉搜索树（#108） ===
# 题目：升序数组转高度平衡的 BST
# 示例：nums=[-10,-3,0,5,9] → [0,-3,9,-10,null,5]
# 易错点：
#   - mid = len(nums) // 2，中间元素当根
#   - nums[:mid] 给左子树，nums[mid+1:] 给右子树
#   - 空数组返回 None
class Solution(object):
    def sortedArrayToBST(self, nums):
        if not nums:
            return None
        mid = len(nums) // 2
        root = TreeNode(nums[mid])
        root.left = self.sortedArrayToBST(nums[:mid])
        root.right = self.sortedArrayToBST(nums[mid+1:])
        return root

# === 第77题：二叉树的最近公共祖先（#236） ===
# 题目：给二叉树和两个节点 p、q，返回它们的最近公共祖先
# 示例：root=[3,5,1,6,2,0,8,null,null,7,4], p=5, q=1 → 3
# 易错点：
#   - 递归出口：root 为空 / root 就是 p / root 就是 q → 直接返回 root
#   - 左右都非空 → 当前 root 就是 LCA
#   - 只有一边非空 → 把非空的那边**往上递**
#   - 单边找到的那个返回的可能是「p/q 本人」而不是 LCA，靠上层判断
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        if not root or root == p or root == q:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left and right:
            return root
        return  left if left else right
# === 第78题：两个数组的交集（#349） ===
# 题目：返回两数组的交集（去重，顺序随意）
# 示例：nums1=[1,2,2,1], nums2=[2,2] → [2]
# 易错点：
#   - 列表要先转 set 才能用 &（列表不支持 &）
#   - 结果要转回 list
#   - 别写成 set(nums1 & nums2)
class Solution(object):
    def intersection(self, nums1, nums2):
        return list(set(nums1) & set(nums2))

# === 第77题：二叉搜索树的最近公共祖先（#235） ===
# 题目：给 BST 和节点 p、q，找最近公共祖先
# 示例：root=[6,2,8,0,4,7,9,null,null,3,5], p=2, q=8 → 6
# 易错点：
#   - p、q 是节点，比较用 p.val / q.val
#   - 都小于 root → 往左；都大于 root → 往右
#   - 否则（分居两侧）→ root 就是 LCA
class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        if not root or root == q or root == p:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left and right :
            return root
        return left if left else right
# === 第78题：二分查找（#704） ===
# 题目：升序数组里找 target 的下标，找不到返回 -1
# 示例：nums=[-1,0,3,5,9,12], target=9 → 4
# 易错点：
#   - mid = (left+right)//2 要放进 while 循环里（每次重新取）
#   - 循环条件：left <= right（带等号）
#   - 找到 nums[mid]==target → return mid
#   - nums[mid]<target → left=mid+1；>target → right=mid-1
#   - 循环走完没找到 → return -1
class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums)-1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
        return -1

# === 第79题：移除元素（#27） ===
# 题目：原地移除等于 val 的元素，返回新长度
# 示例：nums=[3,2,2,3], val=3 → 2
# 易错点：
#   - 双指针：fast 遍历/slow 记录留的位置
#   - nums[fast] != val 才挪：nums[slow] = nums[fast]，slow += 1
#   - 返回 slow 是新长度，不返回数组
class Solution(object):
    def removeElement(self, nums, val):
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != val:
                nums[slow] = nums[fast]
                slow += 1
        return slow
       
# === 第80题：反转字符串（#344） ===
# 题目：原地反转字符数组 s
# 示例：["h","e","l","l","o"] → ["o","l","l","e","h"]
# 易错点：
#   - 双指针 left=0 / right=len-1
#   - 交换：s[left], s[right] = s[right], s[left]
#   - while left < right，往中间走
#   - 不用 return（原地改）
class Solution(object):
    def reverseString(self, s):
        left, right = 0, len(s)-1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1

            
# === 第81题：二叉搜索树的插入操作（#701） ===
# 题目：往 BST 插入一个值，返回根节点
# 示例：root=[4,2,7,1,3], val=5 → [4,2,7,1,3,5]
# 易错点：
#   - 空节点 = 插入位置 → 新建节点返回（TreeNode）
#   - val < root.val 往左，> 往右
#   - 递归结果必须接回 root.left / root.right
#   - 最后 return root
class Solution(object):
    def insertIntoBST(self, root, val):
        if not root:
            return TreeNode(val)
        if val < root.val:
            root.left = self.insertIntoBST(root.left, val)
        if val > root.val:
            root.right = self.insertIntoBST(root.right, val)
        return root
        

# === 第84题：二分查找（#704） ===
# 题目：升序数组 nums 中找 target 的下标，找不到返回 -1
# 示例：nums=[-1,0,3,5,9,12], target=9 → 4；target=2 → -1
# 易错点：
#   - mid 必须在 while 循环**里面**重算，写在循环外 → 死循环
#   - 区间定义要统一：right=len(nums)-1 配 while left <= right（左闭右闭）
#   - 循环结束后要 return -1，否则找不到时返回 None
#   - 不要写 nums[0]>target 之类的预处理，空数组会 IndexError
class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid -1
            elif nums[mid] == target:
                return mid
        return -1

# === 第85题：有序数组的平方（#977） ===
# 题目：升序数组 nums，返回每个数平方后**升序**的结果
# 示例：[-4,-1,0,3,10] → [0,1,9,16,100]
# 易错点：
#   - 比较的是**数值**的绝对值：abs(nums[left]) vs abs(nums[right])，不是 abs(left)
#   - 平方后最大值一定在两头 → 从后往前填，k 从 len(nums)-1 开始往 0 走
#   - 数组长度用 len(nums)，k 是"当前要填的下标"，别让两个含义共用一个变量
#   - while left <= right，带等号：left==right 时还剩最后一个元素要填 result[0]
class Solution(object):
    def sortedSquares(self, nums):
        size = len(nums)
        k = len(nums) - 1
        result = [0] * size
        left, right = 0, k
        while left <= right:
            if abs(nums[left]) >= abs(nums[right]):
                result[k] = nums[left] ** 2
                left += 1
            else:
                result[k] = nums[right] ** 2
                right -= 1
            k -= 1
        return result

# === 第86题：修剪二叉搜索树（#669） ===
# 【12-12 · +15天复习】写在这，不要改第61题
# 题目：修剪 BST，使所有节点值都在 [low, high] 内
# 示例：root=[1,0,2], low=1, high=2 → [1,null,2]
# 易错点：
#   - 根<low → 左子树全<low，扔左看右：return self.trimBST(root.right, low, high)
#   - 根>high → 右子树全>high，扔右看左：return self.trimBST(root.left, low, high)
#   - 在范围内 → 保留根，递归修剪左右，结果要接回 root.left / root.right
#   - 最后 return root；空树返回 None
class Solution(object):
    def trimBST(self, root, low, high):
        if not root:
            return None
        if root.val < low:                     # 根太小 → 左子树全废，只看右
            return self.trimBST(root.right, low, high)
        if root.val > high:                    # 根太大 → 右子树全废，只看左
            return self.trimBST(root.left, low, high)
        root.left = self.trimBST(root.left, low, high)     # 在范围内：保留根，左右分别修剪后接回
        root.right = self.trimBST(root.right, low, high)
        return root

# === 第87题：移除元素（#27） ===
# 【12-12 · +3天复习】写在这，不要改第79题；参考解在 solutions/0079RemoveElement.py
# 题目：原地移除等于 val 的元素，返回新长度
# 示例：nums=[3,2,2,3], val=3 → 2
# 易错点：
#   - 双指针：fast 遍历 / slow 记录"下一个该放的位置"
#   - fast 必须遍历整个数组：range(len(nums))，写成 len(nums)-1 会漏最后一个
#     （[1] val=3 会返回 0，[4,5] val=4 会返回 0，都是错的）
#   - nums[fast] != val 才挪：nums[slow] = nums[fast]，slow += 1
#   - 返回 slow（新长度），不返回数组
class Solution(object):
    def removeElement(self, nums, val):
        slow = 0
        for fast in range(len(nums)):          # 必须遍历整个数组，不能写 len(nums)-1
            if nums[fast] != val:
                nums[slow] = nums[fast]
                slow += 1
        return slow

# === 第88题：螺旋矩阵 II（#59） ===
# 【12-13 · +1天复习】写在这，不要改前面写过的题
# 题目：给你正整数 n，生成 n×n 矩阵，元素按 1 到 n² 顺时针螺旋排列
# 示例：n=3 → [[1,2,3],[8,9,4],[7,6,5]]；n=1 → [[1]]
# 易错点：
#   - 建矩阵必须用列表推导式 [[0]*n for _ in range(n)]，
#     不能用 [[0]*n]*n（n 行会指向同一个列表，写一格所有行都变）
#   - 四个边界 top/bottom/left/right，每圈走四段：
#     ① 左→右（行=top） ② 上→下（列=right） ③ 右→左（行=bottom） ④ 下→上（列=left）
#   - 每段走完立刻收缩对应边界：top+=1 / right-=1 / bottom-=1 / left+=1
#   - 每段之后要 break 检查（top>bottom 或 left>right），防止只剩一行/一列时重复走
#   - range 用左闭右闭：range(left, right+1)；倒着走：range(right, left-1, -1)
#   - 每格两件事：matrix[行][列] = num，然后 num += 1；循环条件 num <= n*n
class Solution(object):
    def generateMatrix(self, n):
        matrix = [[0] * n for _ in range(n)]   # 必须用推导式，每行独立
        top, bottom = 0, n - 1
        left, right = 0, n - 1
        num = 1
        while num <= n * n:
            for j in range(left, right + 1):           # ① 左→右（行=top）
                matrix[top][j] = num
                num += 1
            top += 1
            if top > bottom:
                break

            for j in range(top, bottom + 1):           # ② 上→下（列=right）
                matrix[j][right] = num
                num += 1
            right -= 1
            if left > right:
                break

            for j in range(right, left - 1, -1):       # ③ 右→左（行=bottom）
                matrix[bottom][j] = num
                num += 1
            bottom -= 1
            if top > bottom:
                break

            for i in range(bottom, top - 1, -1):       # ④ 下→上（列=left）
                matrix[i][left] = num
                num += 1
            left += 1
        return matrix

# === 第89题：有序数组的平方（#977） ===
# 【12-13 · +3天复习】写在这，不要改第85题；参考解在 solutions/0080SquaresOfASortedArray.py
# 题目：升序数组 nums，返回每个数平方后**升序**的结果
# 示例：[-4,-1,0,3,10] → [0,1,9,16,100]
# 易错点：
#   - 比较的是**数值**的绝对值：abs(nums[left]) vs abs(nums[right])，不是 abs(left)
#   - 平方后最大值一定在两头 → 从后往前填，k 从 len(nums)-1 开始往 0 走
#   - size 管长度、k 管下标，别让一个变量同时表示两件事
#   - while left <= right，带等号：left==right 时还剩最后一个元素要填 result[0]
#   - 填进去要 **2（12-11 默写时漏过这一步）
class Solution(object):
    def sortedSquares(self, nums):
        size = len(nums)          # size 只管长度
        k = size - 1              # k 只管"当前要填的下标"
        result = [0] * size
        left, right = 0, size - 1
        while left <= right:      # 带等号：left==right 时还剩最后一个要填 result[0]
            if abs(nums[left]) >= abs(nums[right]):   # 比的是数值，不是下标
                result[k] = nums[left] ** 2
                left += 1
            else:
                result[k] = nums[right] ** 2
                right -= 1
            k -= 1
        return result

# === 第90题：把二叉搜索树转换为累加树（#538） ===
# 【12-14 · +15天复习】写在这，不要改第65/68题；参考解在 solutions/0069ConvertBSTToGreaterTree.py
# 题目：给 BST 的每个节点加上"比它大或等于的所有节点值之和"
# 示例：root=[4,1,6,0,2,5,7,null,null,null,3,null,null,null,8] → [30,36,21,36,35,26,15,null,null,null,33,null,null,null,8]
#      （简化看：root=[1,0,2] → [3,3,2]）
# 易错点：
#   - 关键在遍历顺序：**反中序**（右 → 根 → 左），这样是从大到小走
#   - 用一个累加变量 total，边走边加：total += root.val，然后 root.val = total
#   - total 要能被递归里的每一层改到 → 在最外层方法里定义，递归用 nonlocal total
#     （或者把 total 作为参数传进去）
#   - 递归返回的是**子树**，要接回去：root.right = self.xxx(root.right)；root.left = self.xxx(root.left)
#   - 最后 return root
#   - 别用 root.index(...) —— TreeNode 没有 index 方法
class Solution(object):
    def convertBST(self, root):
        total = 0
        def dfs(root):
            nonlocal total
            if not root:
                return 
            dfs(root.right)
            total += root.val
            root.val = total
            dfs(root.left)
        dfs(root)
        return root



# === 第91题：长度最小的子数组（#209） ===
# 【12-14 · +3天复习】写在这；参考解在 solutions/0081MinimumSizeSubarraySum.py
# 题目：全是正整数的数组 nums 和正整数 target，找出和 >= target 的**最短连续子数组**长度；没有就返回 0
# 示例：target=7, nums=[2,3,1,2,4,3] → 2（子数组 [4,3]）
#      target=11, nums=[1,1,1,1,1,1,1,1] → 0
# 易错点：
#   - 滑动窗口：right 每轮往右扩一格 sum += nums[right]（外层 for 驱动）
#   - 内层用 **while**（不是 if）：sum 合格就一直缩，缩到不合格为止
#     （[1,1,1,1,10] target=10 那个例子，只缩一次会漏掉更短的答案）
#   - while 条件是 sum **>=** target，等于也合格；写成 > 会漏掉"刚好等于"的窗口
#   - min_len 要用 min(min_len, right - left + 1) 取小，**不能直接覆盖**
#     （后面遇到的窗口可能比前面的长，一覆盖就把更短的答案冲掉了）
#   - min_len 初值 float('inf')；最后 return 0 if min_len == float('inf') else min_len
#   - 别把变量叫 sum（会盖住 Python 内置的 sum 函数），用 total / cur 更稳
class Solution(object):
    def minSubArrayLen(self, target, nums):
        total = 0
        left = 0
        min_size = float('inf')
        for right in range(len(nums)):
            total += nums[right]
            while total >= target:
                
                min_size = min(min_size, right - left +1)
                total -= nums[left]
                left += 1
        return 0 if min_size == float('inf') else min_size


# === 第92题：二分查找（#704） ===
# 【12-15 · +7天复习】写在这，不要改前面写过的题；参考解在 solutions/0078BinarySearch.py
# 题目：升序且无重复的数组 nums，target 存在返回下标，不存在返回 -1
# 示例：nums=[-1,0,3,5,9,12], target=9 → 4；target=2 → -1
# 易错点：
#   - 左闭右闭：left, right = 0, len(nums)-1；循环条件 while left <= right（带等号）
#   - mid **必须在循环里每轮重算**：mid = (left + right) // 2（写在循环外会死循环，12-08 犯过）
#   - 三种情况：相等 return mid；nums[mid] < target → left = mid + 1；否则 right = mid - 1
#   - 循环结束还没找到 → 末尾 return -1（漏了会返回 None）
#   - 空数组不用单独判：left=0, right=-1，循环条件不成立，直接落到 return -1
class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1



# === 第93题：反转字符串（#344） ===
# 【12-15 · +7天复习】写在这，不要改前面写过的题；参考解在 solutions/0077ReverseString.py
# 题目：把字符数组 s **原地**反转，不返回新数组（方法没有返回值）
# 示例：["h","e","l","l","o"] → ["o","l","l","e","h"]
# 易错点：
#   - 参数是 s 不是 nums（12-08 把参数名写错过）
#   - 双指针从两头往中间走：s[left], s[right] = s[right], s[left]
#   - 交换完 left += 1、right -= 1；循环条件 while left < right（相等时不用换）
#   - 原地改，**不要 return**（题目要求原地修改，return 新列表没用）
class Solution(object):
    def reverseString(self, s):
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1


# === 第94题：两个数组的交集（#349） ===
# 【12-16 · +15天复习】写在这，不要改前面写过的题；参考解在 solutions/0071IntersectionOfTwoArrays.py
# 题目：给两个整数数组 nums1、nums2，返回它们的交集（**去重**，顺序任意）
# 示例：nums1=[1,2,2,1], nums2=[2,2] → [2]
#      nums1=[4,9,5], nums2=[9,4,9,8,4] → [9,4]（顺序无所谓）
# 易错点：
#   - 先各自转 set 去重：set(nums1)、set(nums2)；**列表不能直接求交集**
#   - 交集用 &：set(nums1) & set(nums2)（差集 -、并集 |）
#   - 返回要转回 **list**：list(set(nums1) & set(nums2))
#   - 别用两层 for 硬找（会重复、还慢）；也不用担心顺序，题目说任意
class Solution(object):
    def intersection(self, nums1, nums2):
        return list(set(nums1) & set(nums2))

# === 第95题：移除元素（#27） ===
# 【12-16 · +7天复习】写在这，不要改前面写过的题；参考解在 solutions/0079RemoveElement.py
# 题目：原地删除 nums 里所有等于 val 的元素，返回剩下元素的个数 k（nums 前 k 个要是剩下的元素，顺序可改）
# 示例：nums=[3,2,2,3], val=3 → k=2（nums 前 2 个是 [2,2]）
#      nums=[0,1,2,2,1,3,4,2], val=2 → k=5（前 5 个是 [0,1,1,3,4] 的任意顺序）
# 易错点：
#   - 快慢指针：slow 记录"下一个要写的位置"（从 0 开始），fast 扫描全部元素
#   - fast 必须用 **range(len(nums))** 全遍历，别写成 range(len(nums)-1)（会漏最后一个，12-09 犯过）
#   - 只有 **nums[fast] != val** 时才写：nums[slow] = nums[fast]; slow += 1
#   - 最后 **return slow**（返回的是个数，不是数组、也不是下标）
#   - 不要用 for x in nums 然后 nums.remove（会漏元素）；也不用新建数组，题目要求原地
class Solution(object):
    def removeElement(self, nums, val):
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != val:
                nums[slow] = nums[fast]
                slow += 1
        return slow

# === 第96题：有序数组的平方（#977） ===
# 【12-17 · +7天复习】写在这，不要改前面写过的题；参考解在 solutions/0080SquaresOfASortedArray.py
# 题目：nums 按非递减排列（含负数），返回每个数平方后组成的新数组，要求也非递减
# 示例：[-4,-1,0,3,10] → [0,1,9,16,100]
#       [-7,-3,2,3,11] → [4,9,9,49,121]
# 易错点：
#   - 平方后最大的值一定在**两头**（绝对值最大），双指针从两头夹、从后往前填
#   - 比较的是 abs(nums[left]) 和 abs(nums[right])，别拿下标 left/right 去比
#   - 填进去要 **2（平方），别漏
#   - 两个量分开：result 长度 = len(nums)，k（下标）从 len(nums)-1 开始递减
#   - 循环条件 while left <= right（带等号，最后一个元素要填到 result[0]）
#   - 返回 result 新数组，不原地改 nums
class Solution(object):
    def sortedSquares(self, nums):
        k = len(nums) - 1
        left, right = 0, k
        res = []
        while left <= right:
            if abs(nums[left]) >= abs(nums[right]):
                res.append(nums[left] ** 2)
                left += 1
            else:
                res.append(nums[right] ** 2)
                right -= 1
        res.reverse()
        return res


# === 第97题：设计链表（#707） ===
# 【12-17 · +3天复习】写在这，不要改前面写过的题；参考解在 solutions/0084DesignLinkedList.py
# 提示：ListNode 本文件前面已经定义过，直接用
# 题目：实现 MyLinkedList（下标从 0 开始），5 个操作：
#   get(index)              第 index 个节点的值；下标无效返回 -1
#   addAtHead(val)          头插
#   addAtTail(val)          尾插
#   addAtIndex(index, val)  插到第 index 个节点之前；index == size 相当于尾插；index > size 什么都不做
#   deleteAtIndex(index)    删第 index 个节点；下标无效什么都不做
# 示例：addAtHead(1) → addAtTail(3) → addAtIndex(1,2) → get(1)=2 → deleteAtIndex(1) → get(1)=3
# 易错点：
#   - __init__ 里 self.dummy = ListNode()、self.size = 0（都要 self.，不然是局部变量）
#   - 从 dummy 出发走 index 步停在**前驱**；get 要拿第 index 个 → 走 index+1 步
#   - 越界：get / deleteAtIndex 用 index < 0 or index >= self.size；addAtIndex 用 index > self.size（== size 合法）
#   - 插入先接后断：new.next = cur.next; cur.next = new
#   - 每个方法结束 size 要 +1 / -1
#   - for _ in range(index)（别写 for _ in index）
class MyLinkedList(object):

    def __init__(self):
        self.dummy = ListNode()
        self.size = 0

    def get(self, index):
        if index < 0 or index >= self.size:
            return -1
        current = self.dummy
        for _ in range(index + 1):
            current = current.next
        return current.val

    def addAtHead(self, val):
        node = ListNode(val)
        current = self.dummy
        node.next = current.next
        current.next = node
        self.size += 1

    def addAtTail(self, val):
        node = ListNode(val)
        current = self.dummy
        while current.next:
            current = current.next
        current.next = node
        self.size += 1

    def addAtIndex(self, index, val):
        if index < 0 or index > self.size:
            return 
        node = ListNode(val)
        current = self.dummy
        for _ in range(index):
            current = current.next
        node.next = current.next
        current.next = node

        self.size += 1


    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size:
            return 
        current = self.dummy

        for _ in range(index):
            current = current.next
        current.next = current.next.next

        self.size -= 1


# === 第98题：长度最小的子数组（#209） ===
# 【12-18 · +7天复习】写在这，不要改前面写过的题；参考解在 solutions/0081MinimumSizeSubarraySum.py
# 题目：正整数数组 nums 和 target，找出和 >= target 的**长度最小**的连续子数组，返回它的长度；不存在返回 0
# 示例：[2,3,1,2,4,3], target=7 → 2（子数组 [4,3]）
#       [1,4,4], target=4 → 1
#       [1,1,1,1,1,1,1,1], target=11 → 0
# 易错点：
#   - 滑动窗口：right 一路向右扩，total += nums[right]
#   - 只有 total >= target（带等号）才进 while 收缩：先记 min_size，再 total -= nums[left]、left += 1
#   - 记长度用 min()：min_size = min(min_size, right - left + 1)
#   - for right in range(len(nums)) —— 写成 for right in nums 会拿"值"当下标 → 越界
#   - 初始 min_size = float('inf')；return 0 if min_size == float('inf') else min_size（别直接返回 inf）
class Solution(object):
    def minSubArrayLen(self, target, nums):
        left,total = 0, 0
        min_size = float('inf')
        for right in range(len(nums)):
            total += nums[right]            
            while total >= target:
                min_size = min(min_size, right - left + 1)
                total -= nums[left]
                left += 1
            
        return 0 if min_size == float('inf') else min_size


# === 第99题：两两交换链表中的节点（#24） ===
# 【12-18 · +3天复习】写在这，不要改前面写过的题；参考解在 solutions/0085SwapNodesInPairs.py
# 提示：ListNode 本文件前面已经定义过，直接用
# 题目：把链表中相邻的两个节点两两交换，返回交换后的头节点；不能改节点 val，只能改 next 指针
# 示例：[1,2,3,4] → [2,1,4,3]；[1,2,3] → [2,1,3]；[] → []；[1] → [1]
# 易错点：
#   - dummy 必须 ListNode() 新建 + dummy.next = head（写成 dummy = head 会成环）
#   - while current.next and current.next.next（两层都要查）
#   - 三句顺序不能反：current.next = second → first.next = second.next → second.next = first
#   - current = first（这一对的尾巴，即下一对的前驱）
class Solution(object):
    def swapPairs(self, head):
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


# === 第100题：四数相加 II（#454） ===
# 【12-19 · +15天复习】写在这，不要改前面写过的题；参考解在 solutions/0073FourSumII.py
# 题目：给定四个整数数组 A、B、C、D，统计有多少个元组 (i, j, k, l) 使 A[i] + B[j] + C[k] + D[l] == 0
# 示例：A=[1,2], B=[-2,-1], C=[-1,2], D=[0,2] → 2（(0,0,0,1) 和 (1,1,0,1)）
# 易错点：
#   - 暴力四重循环 O(n^4) 超时；两两分组，降到 O(n^2)
#   - 先遍历 A+B 的所有和，存进字典（和 -> 出现次数），计数用 count.get(s, 0) + 1
#   - 再遍历 C+D 的和，查「-(c+d)」在不在表里
#   - 累加的是出现次数 count[need]，不是 +1（同一和可能出现多次）
class Solution(object):
    def fourSumCount(self, A, B, C, D):
        count = {}
        for a in A:
            for b in B:
                s = a + b
                count[s] = count.get(s, 0) + 1
        res = 0
        for c in C:
            for d in D:
                target = - (c + d)
                if target in count:
                    res += count[target]
        return res


# === 第101题：赎金信（#383） ===
# 【12-19 · +15天复习】写在这，不要改前面写过的题；参考解在 solutions/0074RansomNote.py
# 题目：给定 ransomNote 和 magazine 两个字符串，判断 ransomNote 能不能由 magazine 里的字符组成（每个字符只能用一次）
# 示例：ransomNote="aa", magazine="aab" → True；ransomNote="aa", magazine="ab" → False
# 易错点：
#   - 先统计 magazine 每个字符的库存（字典计数，counts.get(c, 0) + 1）
#   - 再遍历 ransomNote，每用一个字符就 counts[c] = counts.get(c, 0) - 1
#   - 减到 < 0 → 库存不够 → return False
#   - 全部够用 → 最后 return True（别漏这行）
class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        count = {}
        for c in magazine:
            count[c] = count.get(c, 0) + 1
        for c in ransomNote:
            count[c] = count.get(c, 0) - 1
            if count[c] < 0:
                return False
        return True


# === 第102题：反转字符串 II（#541） ===
# 【12-20 · +1天复习】写在这，不要改前面写过的题；参考解在 solutions/0089ReverseStringII.py
# 题目：每 2k 个字符为一段，反转每段前 k 个；剩余不足 k 个全反转；剩余在 k~2k 之间只反转前 k 个
# 示例：s="abcdefg", k=2 → "bacdfeg"；s="abcd", k=2 → "bacd"
# 易错点：
#   - 步长是 2k：range(0, len(s), 2*k)，不是 k
#   - 前 k 个切片反转 s[i:i+k][::-1]；后段 s[i+k:i+2*k] 原样拼回
#   - 切片越界自动截断 → 剩余不足 k / 剩 k~2k 不用单独 if
#   - 用 part.append + ''.join，不要 res +=（字符串不可变，+= 每轮重抄整串，最坏 O(n²)）
class Solution(object):
    def reverseStr(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        part = []
        for i in range(0, len(s), 2 * k):
            part.append(s[i:i + k][::-1] + s[i + k:i + 2 * k])
        return ''.join(part)


# === 第103题：移除链表元素（#203） ===
# 【12-20 · +7天复习】写在这，不要改前面写过的题；参考解在 solutions/0083RemoveLinkedListElements.py
# 题目：删除链表中所有 Node.val == val 的节点，返回新的头节点
# 示例：head=[1,2,6,3,4,5,6], val=6 → [1,2,3,4,5]；head=[7,7,7,7], val=7 → []
# 易错点：
#   - 头节点也可能被删 → dummy = ListNode(); dummy.next = head，最后 return dummy.next
#   - 判断 cur.next.val：该删就 cur.next = cur.next.next，cur 原地不动；不删才 cur = cur.next
#   - 循环条件 while cur.next（不是 while cur）
class Solution(object):
    def removeElements(self, head, val):
        """
        :type head: ListNode
        :type val: int
        :rtype: ListNode
        """
        dummy = ListNode()
        dummy.next = head
        cur = dummy
        while cur.next:
            if cur.next.val == val:
                cur.next = cur.next.next
            else:
                cur = cur.next
        return dummy.next


# === 第104题：环形链表 II（#142） ===
# 【12-21 · +3天复习】写在这，不要改前面写过的题；参考解在 solutions/0088LinkedListCycleII.py
# 题目：返回链表开始入环的第一个节点；无环返回 None（不是判断有没有环的 True/False）
# 示例：head=[3,2,0,-4], pos=1 → 值为 2 的节点；head=[1], pos=-1 → None
# 易错点：
#   - 分两步：① 判环（快 2 慢 1）② 找入口（ptr 回 head，slow 留相遇点，同速 1 步）
#   - 判环循环条件两层：while fast and fast.next（漏一层会报 next 错）
#   - 相遇点 != 入口；返回值是节点对象，return ptr / return None，不是下标也不是 .val
#   - 无环的 return None 放在 while 外面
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


# === 第105题：替换空格（剑指Offer05） ===
# 【12-21 · +1天复习】写在这，不要改前面写过的题；参考解在 solutions/0090ReplaceSpaces.py
# 题目：把字符串 s 中的每个空格替换成 "%20"
# 示例：s="We are happy." → "We%20are%20happy."
# 易错点：
#   - 字符串不可变，不能 s[i] = ...；用列表收集片段 + ''.join
#   - 一个空格换成 3 个字符 "%20"
#   - for ch in s 直接拿字符；最后 return 拼接结果
class Solution(object):
    def replaceSpace(self, s):
        """
        :type s: str
        :rtype: str
        """
        res = []
        for ch in s:
            if ch == ' ':
                res.append('%20')
            else:
                res.append(ch)
        return ''.join(res)


# === 第106题：反转字符串 II（#541） ===
# 【12-22 · +3天复习】写在这，不要改前面写过的题；参考解在 solutions/0089ReverseStringII.py
# 题目：每 2k 个字符为一段，反转每段前 k 个；剩余不足 k 个全反转；剩余在 k~2k 之间只反转前 k 个
# 示例：s="abcdefg", k=2 → "bacdfeg"；s="abcd", k=2 → "bacd"
# 易错点：
#   - 步长是 2k：range(0, len(s), 2 * k)，不是 k
#   - 前 k 个切片反转 s[i:i+k][::-1]；后段 s[i+k:i+2*k] 原样拼回
#   - 切片越界自动截断 → 剩余不足 k / k~2k 不用 if
#   - 用 part.append + ''.join，不要 res +=（+= 最坏 O(n²)）
class Solution(object):
    def reverseStr(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        res = []
        for i in range(0, len(s), 2*k):
            res.append(s[i:i + k][::-1] + s[i + k:i + 2*k])
        return ''.join(res)


# === 第107题：翻转字符串里的单词（#151） ===
# 【12-22 · +1天复习】写在这，不要改前面写过的题；参考解在 solutions/0091ReverseWordsInAString.py
# 题目：反转字符串中单词的顺序；单词之间只留一个空格，去掉首尾空格
# 示例：s="the sky is blue" → "blue is sky the"；s="  hello world  " → "world hello"；s="a good   example" → "example good a"
# 易错点：
#   - s.split() 不带参数：自动按连续空格切分并去掉首尾空格（split(" ") 会留空串）
#   - 反转顺序：words[::-1]
#   - 拼回：' '.join(...)，引号里是一个空格，不是 ''
class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        return ' '.join(s.split()[::-1])


# === 第108题：路径加密（LCR 122，原剑指Offer05 替换空格） ===
# 【12-23 · +3天复习】写在这，不要改前面写过的题；参考解在 solutions/0090ReplaceSpaces.py
# 题目：把路径 path 里的每个 "." 替换成空格 " "，其余字符原样
# 示例：path="a.aef.qerf.bb" → "a aef qerf bb"；path="" → ""
# 易错点：
#   - 字符串不可变，不能 s[i] = ...
#   - for ch in path 收集到 list：命中 "." → append(" ")，其余走 else 原样 append
#   - else 别漏，否则命中替换后还会再拼一份原字符
#   - 最后 ''.join 拼回
class Solution(object):
    def pathEncryption(self, path):
        """
        :type path: str
        :rtype: str
        """
        res = []
        for char in path:
            if char == ".":
                res.append(" ")
            else:
                res.append(char)
        
        return ''.join(res)



# === 第109题：动态口令（LCR 182，原剑指Offer58-II 左旋转字符串） ===
# 【12-23 · +1天复习】写在这，不要改前面写过的题；参考解在 solutions/0092DynamicPassword.py
# 题目：把 password 前 target 个字符搬到末尾（左旋转）
# 示例：password="s3cur1tyC0d3", target=4 → "r1tyC0d3s3cu"；"lrloseumgh", target=6 → "umghlrlose"
# 易错点：
#   - 两段切片：password[target:]（后半段）在前 + password[:target]（前 target 个）在后
#   - 顺序别反：把前 target 个搬到末尾，开头应该是原串第 target 个字符
#   - "+" 对 str 是拼接（新建字符串，O(n)）
class Solution(object):
    def dynamicPassword(self, password, target):
        """
        :type password: str
        :type target: int
        :rtype: str
        """
        return password[target:] + password[:target]




# === 第110题：用栈实现队列（#232） ===
# 【12-24 · +1天复习】写在这，不要改前面写过的题；参考解在 solutions/0093ImplementQueueUsingStacks.py
# 题目：用两个栈实现先入先出的队列，支持 push / pop / peek / empty
# 示例：q.push(1); q.push(2); q.peek() → 1; q.pop() → 1; q.empty() → False
# 易错点：
#   - in_stack 只进、out_stack 只出
#   - pop / peek 前先倒一手：只有 out_stack 为空时才把 in_stack 逐个搬到 out_stack
#   - out_stack 不空时千万别倒，新元素压上去会插队
#   - empty 要两个栈都空；peek 只看不取用 [-1]
class MyQueue(object):

    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        """
        :type x: int
        :rtype: None
        """
        self.in_stack.append(x)

    def pop(self):
        """
        :rtype: int
        """
        self.pour()
        return self.out_stack.pop()

    def peek(self):
        """
        :rtype: int
        """
        self.pour()
        return self.out_stack[-1]

    def empty(self):
        """
        :rtype: bool
        """
        return not self.in_stack and not self.out_stack
    def pour(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())


# === 第111题：链表相交（面试题 02.07） ===
# 【12-24 · +3天复习】写在这，不要改前面写过的题；参考解在 solutions/0087IntersectionOfTwoLinkedLists.py
# 题目：给你两个单链表的头节点 headA 和 headB，找出并返回两个单链表相交的起始节点；若不相交返回 None
# 示例：A = [4,1,8,4,5], B = [5,6,1,8,4,5] → 相交于值为 8 的节点
# 易错点：
#   - 比较的是节点对象（a != b），不是 val
#   - 互补双指针：a 走到头跳到 headB，b 走到头跳到 headA，两人总路程都是 lenA + lenB
#   - 判空用 a is None / b is None
#   - 不相交时循环结束 a、b 同为 None，直接 return a 即可
class Solution(object):
    def getIntersectionNode(self, headA, headB):
        """
        :type headA: ListNode
        :type headB: ListNode
        :rtype: ListNode
        """
        a, b = headA, headB
        while a != b:
            a = headB if a is None else a.next
            b = headA if b is None else b.next
        return a


# === 第112题：用队列实现栈（#225） ===
# 【12-25 · +1天复习】写在这，不要改前面写过的题；参考解在 solutions/0094ImplementStackUsingQueues.py
# 题目：只用一个队列实现后入先出的栈，支持 push / pop / top / empty（队列只能队尾进、队头出）
# 示例：push(1); push(2); top() → 2; pop() → 2; empty() → False
# 易错点：
#   - 栈顶固定在队头：新元素入队尾后，把前面 size-1 个逐个出队头、再入队尾（轮转一圈）
#   - 循环次数是 len(self.q) - 1，别多转
#   - pop 用 pop(0) 取队头；top 用 q[0] 只看不出；empty 用 not q
class MyStack(object):

    def __init__(self):
        self.q = []

    def push(self, x):
        """
        :type x: int
        :rtype: None
        """
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.pop(0))

    def pop(self):
        """
        :rtype: int
        """
        return self.q.pop(0)

    def top(self):
        """
        :rtype: int
        """
        return self.q[0]

    def empty(self):
        """
        :rtype: bool
        """
        return not self.q


# === 第113题：动态口令（LCR 182，原剑指Offer58-II 左旋转字符串） ===
# 【12-25 · +3天复习】写在这，不要改前面写过的题；参考解在 solutions/0092DynamicPassword.py
# 题目：把 password 前 target 个字符搬到末尾（左旋转）
# 示例：password="s3cur1tyC0d3", target=4 → "r1tyC0d3s3cu"；"lrloseumgh", target=6 → "umghlrlose"
# 易错点：
#   - 两段切片再拼接：后半段在前、前 target 个在后
#   - 别加 [::-1]（反转会改变段内顺序）；切片边界可省略
#   - "+" 对 str 是拼接，新建字符串 O(n)
class Solution(object):
    def dynamicPassword(self, password, target):
        """
        :type password: str
        :type target: int
        :rtype: str
        """
        return password[target:] + password[:target]

# ============================================================
# === 第114题：用栈实现队列（#232）
# ============================================================
# 【12-26 复习 · +3天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0093ImplementQueueUsingStacks.py
#
# 题目：请你仅使用两个栈实现先入先出队列 MyQueue，支持：
#   push(x) 将元素推到队尾 / pop() 从队头移除并返回 / peek() 返回队头 / empty() 是否为空
# 示例：push(1); push(2); peek() → 1; pop() → 1; empty() → False
# 易错点：
#   1. 两个栈分工：in_stack 只进（append），out_stack 只出（pop / [-1]）
#   2. pop / peek 前先 pour()：仅 out_stack 为空时，把 in_stack 逐个 pop 压进 out_stack
#   3. pour 里 while 的条件是 self.in_stack（写成 out_stack 会 IndexError）
#   4. out_stack 不空时不能倒（新元素会压到老元素上方插队）
#   5. peek 用 out_stack[-1] 只看不取；empty 要两栈都空


class MyQueue(object):

    def __init__(self):
        pass

    def push(self, x):
        pass

    def pop(self):
        pass

    def peek(self):
        pass

    def empty(self):
        pass

    def pour(self):
        pass


# ============================================================
# === 第115题：反转字符串 II（#541）
# ============================================================
# 【12-26 复习 · +7天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0089ReverseStringII.py
#
# 题目：给定字符串 s 和整数 k，从开头起每 2k 个字符一段，每段前 k 个字符反转；
#       剩余不足 k 个则全部反转，剩余在 k~2k 之间则反转前 k 个，其余原样
# 示例：s = "abcdefg", k = 2 → "bacdfeg"
#       s = "abcd", k = 2 → "badc"
# 易错点：
#   1. 用 for i in range(0, len(s), 2 * k) 分段（步长写 2 * k，别写 2k）
#   2. 前 k 个：s[i:i+k][::-1]；后 k 个：s[i+k:i+2*k] 原样；切片越界自动截断，不用 if
#   3. 用列表收集 part.append(...) 再 ''.join(part)，不要 res += 字符串（会按字符 extend）
#   4. 字符串不可变，不能直接改 s[i]


class Solution(object):
    def reverseStr(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        pass


# ============================================================
# === 第116题：用队列实现栈（#225）
# ============================================================
# 【12-27 复习 · +3天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0094ImplementStackUsingQueues.py
#
# 题目：请你仅使用一个队列实现后入先出（LIFO）的栈 MyStack，支持：
#   push(x) 压入栈顶 / pop() 移除并返回栈顶 / top() 返回栈顶 / empty() 是否为空
# 示例：push(1); push(2); top() → 2; pop() → 2; empty() → False
# 易错点：
#   1. 队列只能从队头出、队尾进（不是两头都能出）
#   2. 单队列轮转：push 先 append 入队，再把新元素前面 size-1 个逐个搬到队尾 → 新元素转到队头
#   3. 循环次数是 len(self.q) - 1（别忘 self.；len 是入队后的长度）
#   4. pop 用 q.pop(0) 取队头；top 用 q[0] 只看不取；empty 是 not q
#   5. 代价：push O(n)，pop/top/empty O(1)


class MyStack(object):

    def __init__(self):
        pass

    def push(self, x):
        pass

    def pop(self):
        pass

    def top(self):
        pass

    def empty(self):
        pass


# ============================================================
# === 第117题：路径加密（LCR 122，原剑指Offer05 替换空格）
# ============================================================
# 【12-27 复习 · +7天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0090ReplaceSpaces.py
#
# 题目：一段路径 path 以 "." 作为分隔符，把 path 中每个 "." 替换成空格 " "，返回新字符串
# 示例：path = "a.aef.qerf.bb" → "a aef qerf bb"
# 方法名：pathEncryption(self, path)
# 易错点：
#   1. 字符串不可变，不能 path[i] = " "
#   2. 判的是 "."，追加的是 " "（" " 是空格，别写反）
#   3. 用 res 列表收集：命中 append(" ")，否则 else append(ch)（else 别漏）
#   4. 最后 ''.join(res) 拼回字符串返回，别漏 return


class Solution(object):
    def pathEncryption(self, path):
        """
        :type path: str
        :rtype: str
        """
        pass


# ============================================================
# === 第118题：移除链表元素（#203）
# ============================================================
# 【12-28 复习 · +15天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0083RemoveLinkedListElements.py（ListNode 已在本文件顶部定义，直接用）
#
# 题目：给你链表头节点 head 和整数 val，删除链表中所有 val 节点，返回新的头节点
# 示例：head = [1,2,6,3,4,5,6], val = 6 → [1,2,3,4,5]
#       head = [], val = 1 → []
#       head = [7,7,7,7], val = 7 → []
# 易错点：
#   1. 头节点也可能要被删 → 用虚拟头节点 dummy = ListNode(0); dummy.next = head
#   2. 判的是 cur.next.val（不是 cur.val），循环 while cur.next
#   3. 删的时候 cur 原地不动（新的 cur.next 可能还是 val）；只有没删才 cur = cur.next
#   4. 结束 return dummy.next（不是 return head）


class Solution(object):
    def removeElements(self, head, val):
        """
        :type head: ListNode
        :type val: int
        :rtype: ListNode
        """
        pass


# ============================================================
# === 第119题：翻转字符串里的单词（#151）
# ============================================================
# 【12-28 复习 · +7天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0091ReverseWordsInAString.py
#
# 题目：给字符串 s，反转其中单词的顺序。输入首尾可能有空格、单词间可能有多个空格；
#       返回单词间用单个空格连接、首尾无空格的字符串
# 示例："the sky is blue" → "blue is sky the"
#       "  hello world  " → "world hello"
# 易错点：
#   1. s.split() 不带参数才自动去首尾空格、合并连续空格；split(" ") 会留下空串 ""
#   2. [::-1] 反转的是单词列表的顺序
#   3. ' '.join(...) 用单个空格拼回（引号里是一个空格）


class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        pass


# ============================================================
# === 第120题：设计链表（#707）
# ============================================================
# 【12-29 复习 · +15天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0084DesignLinkedList.py（ListNode 已在本文件顶部定义，直接用）
#
# 题目：设计链表类 MyLinkedList，支持：
#   get(index) 取第 index 个节点的值（下标从 0 开始，无效返回 -1）
#   addAtHead(val) 在头部加节点 / addAtTail(val) 在尾部加节点
#   addAtIndex(index, val) 在下标 index 的节点前插入；index == 长度则加到末尾；index > 长度不插入
#   deleteAtIndex(index) 下标有效则删除该节点
# 示例：addAtHead(1) → [1]；addAtTail(3) → [1,3]；addAtIndex(1,2) → [1,2,3]；get(1) → 2；deleteAtIndex(1) → [1,3]
# 易错点：
#   1. 取第 index 个：从 dummy 走 index + 1 步；找前驱（插入/删除）：从 dummy 走 index 步
#   2. dummy 占的是「下标 -1」，所以步数比下标多 1
#   3. 越界在开头一次性拦：get/deleteAtIndex 用 index >= size 或 index < 0；addAtIndex 用 index > size
#   4. 每个方法结束都要维护 size（插入 +1、删除 -1）
#   5. addAtTail：while cur.next 停在最后一个节点（不是 while cur，那样会停在 None）
#   6. 插入顺序：先接后断 new.next = cur.next; cur.next = new


class MyLinkedList(object):

    def __init__(self):
        pass

    def get(self, index):
        pass

    def addAtHead(self, val):
        pass

    def addAtTail(self, val):
        pass

    def addAtIndex(self, index, val):
        pass

    def deleteAtIndex(self, index):
        pass


# ============================================================
# === 第121题：动态口令（LCR 182，原剑指Offer58-II 左旋转字符串）
# ============================================================
# 【12-29 复习 · +7天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0092DynamicPassword.py
#
# 题目：把 password 前 target 个字符搬到末尾（左旋转）
# 示例：password = "s3cur1tyC0d3", target = 4 → "r1tyC0d3s3cu"；"lrloseumgh", target = 6 → "umghlrlose"
# 方法名：dynamicPassword(self, password)
# 易错点：
#   1. 两段切片再拼接：后半段 password[target:] 在前、前 target 个 password[:target] 在后
#   2. 别加 [::-1]（反转会改变段内顺序），左旋转只是整段搬家
#   3. "+" 对 str 是拼接，新建字符串 O(n)


class Solution(object):
    def dynamicPassword(self, password, target):
        """
        :type password: str
        :type target: int
        :rtype: str
        """
        pass


# ============================================================
# === 第122题：用栈实现队列（#232）
# ============================================================
# 【12-30 复习 · +7天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0093ImplementQueueUsingStacks.py
#
# 题目：请你仅使用两个栈实现先入先出队列 MyQueue，支持：
#   push(x) 将元素推到队尾 / pop() 从队头移除并返回 / peek() 返回队头 / empty() 是否为空
# 示例：push(1); push(2); peek() → 1; pop() → 1; empty() → False
# 易错点：
#   1. 两个栈分工：in_stack 只进（append），out_stack 只出（pop / [-1]）
#   2. pop / peek 前先 pour()：仅 out_stack 为空时，把 in_stack 逐个 pop 压进 out_stack
#   3. pour 里 while 的条件是 self.in_stack（写成 out_stack 会 IndexError）
#   4. out_stack 不空时不能倒（新元素会压到老元素上方插队）；每元素最多倒一次 → 均摊 O(1)
#   5. peek 用 out_stack[-1] 只看不取；empty 要两栈都空


class MyQueue(object):

    def __init__(self):
        pass

    def push(self, x):
        pass

    def pop(self):
        pass

    def peek(self):
        pass

    def empty(self):
        pass

    def pour(self):
        pass


# ============================================================
# === 第123题：两两交换链表中的节点（#24）
# ============================================================
# 【12-30 复习 · +15天】写在这里，不要改前面已经写过的题
# 参考解：solutions/0085SwapNodesInPairs.py（ListNode 已在本文件顶部定义，直接用）
#
# 题目：给你一个链表 head，两两交换其中相邻的节点，并返回交换后链表的头节点
#       （必须实际换节点，不能只改节点里的值）
# 示例：head = [1,2,3,4] → [2,1,4,3]
#       head = [] → []
#       head = [1] → [1]
# 易错点：
#   1. 头两个节点也要交换 → dummy 要 ListNode(0) 新建；写成 dummy = head 会成环
#   2. 循环条件 while cur.next and cur.next.next（两层都要查，少一层会空指针）
#   3. first / second 每轮在循环内取：first = cur.next; second = first.next
#   4. 三句顺序：cur.next = second → first.next = second.next → second.next = first
#      （first.next = second.next 必须在 second.next = first 之前，否则 second.next 已变）
#   5. 换完这一对，cur = first（这一对的尾巴 = 下一对的前驱）；最后 return dummy.next


class Solution(object):
    def swapPairs(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """
        pass
