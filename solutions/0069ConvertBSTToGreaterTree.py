"""
#538 把二叉搜索树转换为累加树 (Convert BST to Greater Tree)
https://leetcode.cn/problems/convert-bst-to-greater-tree/

题目要求：
  给定一棵 BST，把每个节点的值改成「原树中所有大于等于它的节点值之和」，
  变成一棵累加树。

示例：
  输入：root = [4,1,6,0,2,5,7,null,null,null,3,null,null,null,8]
  输出：[30,36,21,36,35,26,15,null,null,null,33,null,null,null,8]

        4
      /   \
     1     6
    / \   / \
   0   2 5   7
        \     \
         3     8

  变成：
        30
      /    \
     36    21
    / \   / \
   36 35 26 15
        \     \
         33    8

  比如节点 5：原树里 ≥5 的有 5+6+7+8=26 → 变成 26

易错点：
  1. 关键性质：BST 的「反中序遍历」（右→根→左）是**递减**的
  2. 维护一个累加值 total：每访问一个节点，total += node.val，node.val = total
  3. 顺序必须是：右 → 根 → 左
  4. 递归里的累加值要用 nonlocal 或列表引用

思路：反中序遍历 + 累加

Idea:
  反中序（右→根→左）从大到小访问，total 边走边累加，
  走到每个节点时 total 正好 = 所有 ≥ 它的值之和，直接赋值。

Complexity:
  Time: O(n)
  Space: O(h)

Submission Log:
  2026-11-29: 首次提交，一次 AC（二叉树通关第 36/36 题 🎉）
"""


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
