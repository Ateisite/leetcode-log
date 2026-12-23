"""
232. 用栈实现队列 (Implement Queue using Stacks)
https://leetcode.cn/problems/implement-queue-using-stacks/
难度：Easy　专题：栈和队列（第 1 题）

题目要求：
  请你仅使用两个栈实现先入先出队列。队列应当支持一般队列支持的所有操作
  （push、pop、peek、empty）：

  实现 MyQueue 类：
    - void push(int x)       将元素 x 推到队列的末尾
    - int pop()              从队列的开头移除并返回元素
    - int peek()             返回队列开头的元素
    - boolean empty()        如果队列为空，返回 true；否则返回 false

  说明：
    - 你只能使用标准的栈操作 —— 只有 push to top、peek/pop from top、size、
      is empty 操作是合法的
    - 可以用 Python 的 list 来模拟一个栈（只要只用栈的标准操作即可）

示例：
  输入：
    ["MyQueue", "push", "push", "peek", "pop", "empty"]
    [[], [1], [2], [], [], []]
  输出：
    [null, null, null, 1, 1, false]

  解释：
    myQueue.push(1);   // 队列 [1]
    myQueue.push(2);   // 队列 [1, 2]（左边是队头）
    myQueue.peek();    // 返回 1
    myQueue.pop();     // 返回 1，队列变成 [2]
    myQueue.empty();   // 返回 false

  约束：
    - 1 <= x <= 9
    - 最多调用 100 次 push、pop、peek 和 empty
    - 所有操作都有效（空队列不会调用 pop 或 peek）

  进阶：能否让每个操作均摊 O(1)？（n 次操作总共 O(n)）

名词先搞清楚：
  - 栈 stack：后进先出 LIFO —— 像一摞盘子，只能从最上面放、从最上面取。
    Python 里用 list 当栈：`stack.append(x)` 压入，`stack.pop()` 弹出「最后一个」，
    栈顶是 `stack[-1]`，判空 `not stack`。
  - 队列 queue：先进先出 FIFO —— 像排队买饭，从队尾进、从队头出。
    本题要做的：用「后进先出」的栈，拼出一个「先进先出」的队列。

易错点：
  1. 一个栈不够：栈的 pop 取的是最后进去的，队列要取最先进去的，需要一个「倒一手」的地方
  2. 两个栈分工：`in_stack` 只负责进（push），`out_stack` 只负责出（pop/peek）
  3. push 一律压进 in_stack
  4. pop/peek 前先检查 out_stack：为空才把 in_stack 逐个 pop 出来压进 out_stack
     （倒过来之后，最早进队列的就跑到 out_stack 的栈顶了）
  5. out_stack 不空就不要再倒：只有空时才倒，每个元素最多被倒一次 → 均摊 O(1)
     （每次 pop 都倒一遍会变 O(n²)）
  6. pop 是移除并返回，peek 只是返回不移除；empty 要两个栈都空才是 True

思路：
  两个栈分工：in_stack 只负责进（push 一律压进 in 的栈顶），out_stack 只负责出（pop/peek 取它栈顶）
  - pop/peek 之前调用 pour()：仅当 out_stack 为空时，把 in_stack 逐个 pop 出来压进 out_stack
    → 倒完之后这一批最早进队的元素跑到 out_stack 栈顶，正好是队头
  - out_stack 不空就不再倒（再倒会把新元素压到老元素上方插队，顺序就乱了）；
    每个元素最多被倒一次 → 均摊 O(1)
  - empty：两个栈都空才算空

Complexity:
  Time: push O(1)、empty O(1)；pop/peek 均摊 O(1)（n 次操作总共 O(n)，每个元素最多倒一次）
  Space: O(n)（两个栈合计存放全部元素）

Submission Log:
  2026-12-23 AC（自己默写；栈和队列专题第 1 题）
  - 先按框架填过一次 pour()，随后清空重默写通过：
    __init__ 建 in_stack / out_stack 两个 []；push 压 in_stack；pop / peek 先 self.pour() 再取 out_stack 栈顶
    pour(): if not self.out_stack: while self.in_stack: self.out_stack.append(self.in_stack.pop())
  - 本地验证：题目示例；混合场景 push 1,2,3 → pop=1 → push(4) → 依次 pop=2,3,4；200 轮随机对拍 deque 全过
  - 卡点：想不通「out_stack 不空时为什么不能倒」——out 里那一批已经排好序，
    in 里的新元素再倒过去会压在老元素上面（后来者先出），所以只有 out 空了才倒
"""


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
