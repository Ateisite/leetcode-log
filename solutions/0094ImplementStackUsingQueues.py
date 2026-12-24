"""
225. 用队列实现栈 (Implement Stack using Queues)
https://leetcode.cn/problems/implement-stack-using-queues/
难度：Easy　专题：栈和队列（第 2 题）

题目要求：
  请你仅使用两个队列实现一个后入先出（LIFO）的栈，并支持普通栈的全部四种操作
  （push、top、pop 和 empty）：

  实现 MyStack 类：
    - void push(int x)       将元素 x 压入栈顶
    - int pop()              移除并返回栈顶元素
    - int top()              返回栈顶元素
    - boolean empty()        如果栈是空的，返回 true；否则返回 false

  说明：
    - 你只能使用队列的标准操作 —— 也就是 push to back、peek/pop from front、size
      和 is empty 这些操作
    - 所有操作都是有效的（不会对空栈调用 pop 或 top）

示例：
  输入：
    ["MyStack", "push", "push", "top", "pop", "empty"]
    [[], [1], [2], [], [], []]
  输出：
    [null, null, null, 2, 2, false]

  解释：
    myStack.push(1);   // 栈 [1]
    myStack.push(2);   // 栈 [1, 2]（右边是栈顶）
    myStack.top();     // 返回 2
    myStack.pop();     // 返回 2，栈变成 [1]
    myStack.empty();   // 返回 false

  约束：
    - 1 <= x <= 9
    - 最多调用 100 次 push、pop、top 和 empty
    - 每次调用 pop 和 top 都保证栈不为空

  进阶：能否让每个操作均摊 O(1)？（n 次操作总共 O(n)）

名词先搞清楚：
  - 栈 stack：后进先出 LIFO —— 一摞盘子，最后放上去的最先拿走。
  - 队列 queue：先进先出 FIFO —— 排队买饭，从队尾进、从队头出。
    Python 里用 list 模拟队列：append 是队尾进（等价 push to back），
    pop(0) 是队头出（等价 pop from front，注意 pop(0) 本身是 O(n)）。
    `q[0]` 看队头（peek from front），`not q` 判空。

易错点：
  1. 队列只能从队头出、队尾进；栈要「最后进来的先出」——想办法让最新元素站到队头
  2. 一个队列就够：push(x) 先入队，再把队列里前 size-1 个元素依次出队再入队
     （轮转一圈），新来的 x 就被转到队头，正好当栈顶
  3. 也可以用一个辅助队列倒腾，但要多管一个队列的空/换；一个队列轮转更短
  4. 循环次数是「原长度 - 1」：入队后长度是 size，只需转 size-1 个，别多转
  5. pop / top 都是取队头（front），top 只看不删；empty 判队列空即可
  6. 代价：这个单队列写法 push 是 O(n)（n 次 push 最坏 O(n²)），pop/top/empty 都是 O(1)；
     进阶「均摊 O(1)」要换两个队列：push 直接进 q1，pop 时把 q1 前 size-1 个倒进 q2
     再取剩下那个，然后 q1/q2 互换 —— 每个元素只被倒腾一次，均摊 O(1)

思路：
  一个队列 + 轮转：把栈顶固定放在队头（队列仍然只从队头出、队尾进）
  - push(x)：先 append 入队尾；再 for _ in range(len(self.q) - 1):
    self.q.append(self.q.pop(0)) —— 把 x 前面 size-1 个元素逐个出队头、入队尾，转一圈后 x 到队头
  - pop：return self.q.pop(0)（队头即栈顶）；top：return self.q[0] 只看不出队
  - empty：return not self.q

Complexity:
  Time: push O(n)（n 次 push 最坏 O(n²)）；pop / top / empty O(1)
  Space: O(n)

Submission Log:
  2026-12-24 AC（自己默写；栈和队列专题第 2 题，清空后重默写）
  - push: self.q.append(x); for _ in range(len(self.q) - 1): self.q.append(self.q.pop(0))
  - pop: self.q.pop(0)；top: self.q[0]；empty: not self.q
  - 卡点：一开始想不通「一个队列怎么够」——队列只从队头出，靠轮转把新元素送到队头，不需要两头出
"""


class MyStack(object):

    def __init__(self):
        self.q = []

    def push(self, x):
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.pop(0))

    def pop(self):
        return self.q.pop(0)

    def top(self):
        return self.q[0]

    def empty(self):
        return not self.q
