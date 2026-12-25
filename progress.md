# LeetCode Progress Log

> One problem a day, every day counts.

## Progress Summary

| Total | Easy | Medium | Hard |
|-------|------|--------|------|
| 81    | 54   | 27     | 0    |

---

## 2026-10-25

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 144 | Binary Tree Preorder Traversal | Easy | Binary Tree, DFS | 25 min | ✅ |

---

## 2026-10-26

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 145 | Binary Tree Postorder Traversal | Easy | Binary Tree, DFS | 15 min | ✅ |

---

## 2026-10-27

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 94 | Binary Tree Inorder Traversal | Easy | Binary Tree, DFS | 10 min | ✅ |

---

## 2026-10-28

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 102 | Binary Tree Level Order Traversal | Medium | Binary Tree, BFS, Queue | 40 min | ✅ |

---

## 2026-10-30

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 107 | Binary Tree Level Order Traversal II | Medium | Binary Tree, BFS, Queue | 15 min | ✅ |

---

## 2026-10-31

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 199 | Binary Tree Right Side View | Medium | Binary Tree, BFS | 10 min | ✅ |

---

## 2026-10-31

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 637 | Average of Levels in Binary Tree | Easy | Binary Tree, BFS | 15 min | ✅ |

---

## 2026-11-01

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 429 | N-ary Tree Level Order Traversal | Medium | Binary Tree, BFS, Queue | 10 min | ✅ |

---

## 2026-11-02

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 515 | Find Largest Value in Each Tree Row | Medium | Binary Tree, BFS | 10 min | ✅ |

---

## 2026-11-03

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 116 | Populating Next Right Pointers in Each Node | Medium | Binary Tree, BFS | 25 min | ✅ |

---

## 2026-11-04

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 117 | Populating Next Right Pointers in Each Node II | Medium | Binary Tree, BFS | 5 min | ✅ |

---

## 2026-12-25

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 20 | Valid Parentheses | Easy | Stack, String | — | ✅ |

> 复习 2/2：#225 用队列实现栈 ✅（+1天，`len(q)` 漏 `self.` → 改 `len(self.q)` 后过）、LCR 182 动态口令 ✅（+1天一次过）
> 复习检查通过即算过，不重复上力扣提交
> 栈和队列专题第三题：栈存左括号，配对字典 `pairs = {')': '(', ']': '[', '}': '{'}`；右括号先判栈空→False，再比 `pairs[char]` 与栈顶，相等 `stack.pop()`、不等 `return False`；左括号 `append`；结束栈必须为空
> 卡点：四处订正——`'}'` 映射写成 `'['`、`stack.pop(0)` 删错端、`s.pop(0)` 对 str 不成立（改 `append(char)`）、漏「不配对 → return False」的 else

---

## 2026-12-24

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 225 | Implement Stack using Queues | Easy | Stack, Queue, Design | — | ✅ |

> 复习 2/2：#232 用栈实现队列 ✅（+1天，`pour` 循环条件误写 `while self.out_stack` → 改 `while self.in_stack` 后过）、面试题 02.07 链表相交 ✅（+3天一次过）
> 复习检查通过即算过，不重复上力扣提交
> 栈和队列专题第二题（清空后自己重默写 AC）：单队列轮转——push 先入队，再把前面 size-1 个元素逐个 `pop(0)` 出队头、`append` 回队尾，新元素转到队头当栈顶
> 卡点：一开始想不通「一个队列怎么够」——队列仍只从队头出，靠轮转把新元素送到队头（不是两头都出）

---

## 2026-12-23

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 232 | Implement Queue using Stacks | Easy | Stack, Queue, Design | — | ✅ |

> 复习 2/2：LCR 122 路径加密（原剑指Offer05 替换空格）✅（+3天一次过）、LCR 182 动态口令（原剑指Offer58-II）✅（+1天，初稿 `[::-1]` 反转且两段顺序反 → 改 `password[target:] + password[:target]` 后过）
> 栈和队列专题第一题（清空后自己重默写）：in_stack 只进、out_stack 只出；pop/peek 前 pour()——仅 out_stack 为空时把 in 逐个 pop 出来压进 out
> 卡点：为什么 out 不空不能倒——out 里那一批已排好，再倒会让新元素压顶插队；只在空时倒 → 每个元素最多倒一次，均摊 O(1)

## 2026-12-22

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| LCR 122 | Path Encryption（原 剑指Offer05 替换空格） | Easy | String | 10 min | ✅ |
| 151 | Reverse Words in a String | Medium | String, Two Pointers | 10 min | ✅ |
| LCR 182 | Dynamic Password（原 剑指Offer58-II 左旋转字符串） | Easy | String | 10 min | ✅ |

> 力扣页已改名 LCR 122，题干改为 "." → " "，方法改 `pathEncryption(self, path)`
> 写法同：res 列表收集 + `''.join`；`if st == "."` 配 `else`
> 卡点：初稿缺 `else`（多拼原字符）→ 补上后 AC
> LCR 182（原 剑指Offer58-II 左旋转字符串）：`password[target:] + password[:target]`；切片左右边界可省略；`+` 对 str 是拼接（新建字符串 O(n)）
> 卡点：无，一次 AC；进阶原地：整体反转 → 前 target 与剩余各自反转
> 复习 2/2：#151 翻转字符串里的单词 ✅（+1天一次过）、#541 反转字符串 II ✅（+3天，初稿 `res += 字符串` 被列表按字符 extend → 改 `append` 后过；本地 8 组用例）

## 2026-12-21

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 151 | Reverse Words in a String | Medium | String, Two Pointers | 15 min | ✅ |

> 复习 2/2：#142 环形链表 II ✅（+3天，判环 + 找入口两步一次过，Claude 代默写并本地验证）、剑指Offer05 替换空格 ✅（+1天，list 收集 + join 一次过）
> 字符串专题第四题：`s.split()` → `[::-1]` → `' '.join`；split() 不带参数自动去掉首尾空格并合并连续空格
> 关键：`split(" ")` 会保留空串要避开；join 的引号里是一个空格 `' '`
> 卡点：无（进阶原地三步法口述过：整串反转 → 每词反转 → 清多余空格）

---

## 2026-12-20

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 剑指Offer05 | Replace Spaces | Easy | String | 15 min | ✅ |

> 12-21 补做，commit 日期回填到 12-20
> 复习 2/2：#541 反转字符串 II ✅（+1天一次过）、#203 移除链表元素 ✅（+7天一次过，dummy + 删时 cur 原地不动）
> 字符串专题第三题：列表收集（空格 → "%20"，其余照抄）+ `''.join`；同 #541 的 list + join 写法
> 卡点：无；要点是字符串不可变，不能 s[i] 赋值

---

## 2026-12-19

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 541 | Reverse String II | Easy | String | 20 min | ✅ |

> 复习 2/2：#454 四数相加II ✅（+15天，`target = -(c+d)` 订正后过）、#383 赎金信 ✅（+15天一次过）
> 字符串专题第二题：`range(0, len(s), 2*k)` 分段 → `s[i:i+k][::-1]` + `s[i+k:i+2*k]` → `part.append` + `''.join`
> 卡点：初稿 `str` 覆盖内置 / 切片逗号且 2k 漏 `*` / `res =` 每轮覆盖前段 → 三处改对后 AC
> 笔记：list 收集 + join 对比 `res +=`（字符串不可变，+= 每轮重抄整串，最坏 O(n²)）

---

## 2026-12-18

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 142 | Linked List Cycle II | Medium | Linked List, Two Pointers | 35 min | ✅ |

> 复习 2/2：#209 长度最小的子数组 ✅（+7天，删多余 `right += 1` 后过）、#24 两两交换链表中的节点 ✅（+3天，循环条件/节点抓取订正后过）
> 链表专题第六题（链表 7/7 🎉 通关）：先判环（快2慢1，`while fast and fast.next`，`fast == slow` 即有环）→ 再找入口（ptr 回 head、slow 留相遇点，同速 1 步，再遇即入口）
> 卡点：初始完全没思路；拆成两步讲后写出。`a = (n-1)L + c`：a 与 c 差整圈，所以同速走 a 步同时在入口相遇

---

## 2026-12-17

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 面试题02.07 | Intersection of Two Linked Lists | Easy | Linked List, Two Pointers | 30 min | ✅ |

> 复习 2/2：#977 有序数组的平方 ✅（+7天，`res.reverse` 漏括号一次改对）、#707 设计链表 ✅（+3天，两处订正后过）
> 链表专题第五题：自己先写「长度对齐」版（25 行），后改用「互补双指针」6 行版（a 走完 A 跳 headB，b 走完 B 跳 headA）
> 卡点：`while cur_A:` 里漏了两个指针一起前进（无交点会死循环）

---

## 2026-12-16

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 19 | Remove Nth Node From End of List | Medium | Linked List, Two Pointers | 30 min | ✅ |

> 复习 2/2：#349 数组交集 ✅（+15天一次过，4/4 完结）、#27 移除元素 ✅（+7天一次过）
> 链表专题第四题：dummy + 快慢指针固定距离——fast 先走 n 步再 `while fast.next` 同步走（等价于 n+1 步 + `while fast`）
> 卡点复现：dummy=head 覆盖 / `slow, fast = dummy` 拆包 / `for _ in n` / range(n) 配 while fast 少一格

---

## 2026-12-15

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 24 | Swap Nodes in Pairs | Medium | Linked List, Two Pointers | 25 min | ✅ |

> 复习 2/2：#704 二分查找 ✅（+7天一次过）、#344 反转字符串 ✅（+7天一次过）
> 链表专题第三题；两轮改对——dummy 写成 dummy=head（成环）/ while 少一层 and / 漏 first.next=second.next

---

## 2026-12-14

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 707 | Design Linked List | Medium | Linked List, Design | 60 min | ✅ |

> 复习 2/2：#538 BST累加树 ✅（+15天一次过）、#209 长度最小的子数组 ✅（两处订正后过）
> 链表专题第二题；5 个方法里 get 最容易错——dummy 在下标 -1，走 index 步停在**前驱**上，取值得多走一步
> 三轮才写对：局部变量 size / `for _ in index` / 越界漏等号 / 四个方法漏维护 size

---

## 2026-12-13

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 203 | Remove Linked List Elements | Easy | Linked List | 15 min | ✅ |

> 复习 2/2：#59 螺旋矩阵II ✅、#977 有序数组的平方 ✅（两题都由 Claude 代默写并本地验证）
> 链表专题第一题；dummy 虚拟头节点，和 10-22 做的 #206 反转链表同一个技巧

---

## 2026-12-12

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 59 | Spiral Matrix II | Medium | Array, Matrix, Simulation | 20 min | ✅ |

> 复习 2/2：#669 BST修剪 ✅、#27 移除元素 ✅（两题都由 Claude 代默写并本地验证）
> 数组专题最后一题；骨架照搬 10-11 做的 #54 螺旋矩阵，读写反转

---

## 2026-12-11

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 209 | Minimum Size Subarray Sum | Medium | Array, Sliding Window | 40 min | ✅ |

> 复习 2/2：#704 二分查找 ✅、#977 有序数组的平方 ✅
> 第一道滑动窗口；框架由 Claude 给，两处关键空格自己填

---

## 2026-12-10

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 977 | Squares of a Sorted Array | Easy | Array, Two Pointers | 25 min | ✅ |

> 12-11 补做 AC；当天还默写了 #701 ✅ / #27 ❌ / #344 ❌

---

## 2026-12-08

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 704 | Binary Search | Easy | Array, Binary Search, Two Pointers | 15 min | ✅ |
| — | 复习 #236 Lowest Common Ancestor + #349 Intersection of Arrays | — | Review | 25 min | ✅ |

---

## 2026-12-09

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 27  | Remove Element | Easy | Array, Two Pointers | 10 min | ✅ |

---

## 2026-12-07

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 344 | Reverse String | Easy | String, Two Pointers | 10 min | ✅ |

---

## 2026-12-06

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 18 | 4Sum | Medium | Array, Sorting, Two Pointers | 60 min | ✅ |

---

## 2026-12-05

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 15 | 3Sum | Medium | Array, Sorting, Two Pointers | 40 min | ✅ |

---

## 2026-12-04

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 383 | Ransom Note | Easy | Hash Table, String | 15 min | ✅ |
| 454 | 4Sum II | Medium | Hash Table | 25 min | ✅ |

---

## 2026-12-03（清仓复习日）

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 450 | Delete Node in a BST | Medium | Binary Tree, BST | 15 min | ✅ (复习) |
| 202 | Happy Number | Easy | Hash Table, Set | 15 min | ✅ (复习) |
| 349 | Intersection of Two Arrays | Easy | Hash Table, Set | 5 min | ✅ (复习) |
| 106 | Construct BT from Inorder and Postorder | Medium | Binary Tree | 15 min | ✅ (复习) |

---

## 2026-12-02

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 202 | Happy Number | Easy | Hash Table, Set | 20 min | ✅ |

---

## 2026-12-01

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 349 | Intersection of Two Arrays | Easy | Hash Table, Set | 10 min | ✅ |

---

## 2026-11-30

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1 | Two Sum | Easy | Hash Table | 20 min | ✅ |

---

## 2026-11-29

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 538 | Convert BST to Greater Tree | Medium | Binary Tree, BST | 25 min | ✅ |

---

## 2026-11-28

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 108 | Convert Sorted Array to Binary Search Tree | Easy | Binary Tree, BST | 15 min | ✅ |

---

## 2026-11-27

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 669 | Trim a Binary Search Tree | Medium | Binary Tree, BST | 15 min | ✅ |

---

## 2026-11-26

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 450 | Delete Node in a BST | Medium | Binary Tree, BST | 40 min | ✅ |

---

## 2026-11-25

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 701 | Insert into a Binary Search Tree | Medium | Binary Tree, BST | 20 min | ✅ |

---

## 2026-11-24

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 235 | Lowest Common Ancestor of a BST | Medium | Binary Tree, BST | 20 min | ✅ |

---

## 2026-11-23

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 236 | Lowest Common Ancestor of a Binary Tree | Medium | Binary Tree, DFS | 45 min | ✅ |

---

## 2026-11-22

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 501 | Find Mode in Binary Search Tree | Easy | Binary Tree, BST, Counter | 20 min | ✅ |

---

## 2026-11-21

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 530 | Minimum Absolute Difference in BST | Easy | Binary Tree, BST, Inorder | 25 min | ✅ |

---

## 2026-11-20

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 98 | Validate Binary Search Tree | Medium | Binary Tree, DFS, BST | 25 min | ✅ |

---

## 2026-11-19

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 617 | Merge Two Binary Trees | Easy | Binary Tree, DFS | 15 min | ✅ |
| 700 | Search in a Binary Search Tree | Easy | Binary Tree, BST | 15 min | ✅ |

---

## 2026-11-18

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 654 | Maximum Binary Tree | Medium | Binary Tree, Recursion | 25 min | ✅ |

---

## 2026-11-17

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 106 | Construct Binary Tree from Inorder and Postorder | Medium | Binary Tree, Recursion | 20 min | ✅ |

---

## 2026-11-16

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 105 | Construct Binary Tree from Preorder and Inorder | Medium | Binary Tree, Recursion | 40 min | ✅ |

---

## 2026-11-14

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 112 | Path Sum | Easy | Binary Tree, DFS, Backtracking | 25 min | ✅ |

---

## 2026-11-13

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 513 | Find Bottom Left Tree Value | Medium | Binary Tree, BFS | 15 min | ✅ |

---

## 2026-11-12

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 404 | Sum of Left Leaves | Easy | Binary Tree, DFS | 15 min | ✅ |

---

## 2026-11-11

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 257 | Binary Tree Paths | Easy | Binary Tree, DFS, Backtracking | 20 min | ✅ |

---

## 2026-11-10

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 110 | Balanced Binary Tree | Easy | Binary Tree, DFS | 20 min | ✅ |

---

## 2026-11-09

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 222 | Count Complete Tree Nodes | Easy | Binary Tree, DFS | 25 min | ✅ |

---

## 2026-11-08

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 101 | Symmetric Tree | Easy | Binary Tree, DFS | 20 min | ✅ |

---

## 2026-11-07

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 226 | Invert Binary Tree | Easy | Binary Tree, DFS | 10 min | ✅ |

---

## 2026-11-06

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 111 | Minimum Depth of Binary Tree | Easy | Binary Tree, DFS | 15 min | ✅ |

---

## 2026-11-05

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 104 | Maximum Depth of Binary Tree | Easy | Binary Tree, DFS | 20 min | ✅ |

---

## 2026-10-25

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 144 | Binary Tree Preorder Traversal | Easy | Binary Tree, DFS | 25 min | ✅ |

---

## 2026-10-24

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 445 | Add Two Numbers II | Medium | Linked List, Math, Stack | 25 min | ✅ |

---

## 2026-10-23

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 2 | Add Two Numbers | Medium | Linked List, Math | 30 min | ✅ |

---

## 2026-10-22

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 206 | Reverse Linked List | Easy | Linked List | 20 min | ✅ |

---

## 2026-10-21

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 21 | Merge Two Sorted Lists | Easy | Linked List, Two Pointers | 30 min | ✅ |

---

## 2026-10-20

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 50 | Pow(x, n) | Medium | Math, Binary Search | 40 min | ✅ |

---

## 2026-10-19

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 43 | Multiply Strings | Medium | String, Math | 45 min | ✅ |

---

## 2026-10-18

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 67 | Add Binary | Easy | String, Math | 30 min | ✅ |

---

## 2026-10-17

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1232 | Check If It Is a Straight Line | Easy | Array, Math, Geometry | 25 min | ✅ |

---

## 2026-10-16

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 976 | Largest Perimeter Triangle | Easy | Array, Math, Sorting | 15 min | ✅ |
| 860 | Lemonade Change | Easy | Array, Greedy | 20 min | ✅ |

## 2026-10-15

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1491 | Average Salary Excluding Min and Max | Easy | Array, Math | 10 min | ✅ |

---

## 2026-10-13

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1523 | Count Odd Numbers in an Interval Range | Easy | Math | 10 min | ✅ |

---

## 2026-10-12

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 73 | Set Matrix Zeroes | Medium | Array, Matrix | 20 min | ✅ |

---

## 2026-10-11

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 54 | Spiral Matrix | Medium | Array, Matrix, Simulation | 45 min | ✅ |

---

## 2026-10-10

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1572 | Diagonal Sum | Easy | Array, Matrix | 25 min | ✅ |

---

## 2026-10-08

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1672 | Richest Customer Wealth | Easy | Array, Matrix | 20 min | ✅ |
| 1041 | Robot Bounded In Circle | Medium | Math, Simulation | 45 min | ✅ |

---

## 2026-10-07

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1275 | Find Winner on a Tic Tac Toe Game | Easy | Array, Matrix | 40 min | ✅ |

---

## 2026-10-06

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 657 | Robot Return to Origin | Easy | String, Simulation | 15 min | ✅ |

---

## 2026-10-05

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 682 | Baseball Game | Easy | Array, Stack | 35 min | ✅ |

---

## 2026-10-04

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 709 | To Lower Case | Easy | String | 25 min | ✅ |

---

## 2026-10-03

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 58 | Length of Last Word | Easy | String | 10 min | ✅ |

---

## 2026-10-02

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 13 | Roman to Integer | Easy | Hash Table, String | 30 min | ✅ |

---

## 2026-10-01

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 896 | Monotonic Array | Easy | Array | 25 min | ✅ |

---

## 2026-09-30

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1502 | Can Make Arithmetic Progression | Easy | Array, Sorting | 20 min | ✅ |

---

## 2026-09-29

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1822 | Sign of the Product of an Array | Easy | Array, Math | 15 min | ✅ |

---

## 2026-09-28

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 66 | Plus One | Easy | Array, Math | 25 min | ✅ |

---

## 2026-09-27

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 283 | Move Zeroes | Easy | Array, Two Pointers | 30 min | ✅ |

---

## 2026-09-26

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 459 | Repeated Substring Pattern | Easy | String | 25 min | ✅ |

---

## 2026-09-25

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 242 | Valid Anagram | Easy | String, Hash Table | 25 min | ✅ |

---

## 2026-09-24

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 28 | Find the Index of the First Occurrence | Easy | String, Two Pointers | 20 min | ✅ |

---

## 2026-09-23

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 389 | Find the Difference | Easy | String, Hash Table | 30 min | ⬜ |

---

## 2026-09-22

| # | Title | Difficulty | Topics | Time | Status |
|---|-------|------------|--------|------|--------|
| 1768 | Merge Strings Alternately | Easy | Two Pointers, String | 30 min | ✅ |

---

## Log Format

Each day, add a new date section and fill in the table.

- **Time**: How long you spent (minutes)
- **Status**: ✅ Solved | ❌ Looked at solution | ⏰ Timeout
