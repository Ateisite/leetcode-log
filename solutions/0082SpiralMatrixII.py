"""
#59 螺旋矩阵 II (Spiral Matrix II)
https://leetcode.cn/problems/spiral-matrix-ii/

题目要求：
  给你一个正整数 n，生成一个 n × n 的矩阵，
  矩阵里的元素按 **1 到 n²** 的顺序**顺时针螺旋**排列。

示例：
  输入：n = 3
  输出：
    [[1, 2, 3],
     [8, 9, 4],
     [7, 6, 5]]

  输入：n = 1
  输出：[[1]]

易错点：
  1. 这题不考新算法，考的是**四个边界变量**怎么维护：
     top（下界）、bottom（下界）、left、right
  2. 二维数组必须用列表推导式建，不能用乘法：
       matrix = [[0] * n for _ in range(n)]   ✅ 每行独立
       matrix = [[0] * n] * n                 ❌ 所有行是同一个列表，改一行全变
  3. 一圈分四段，顺序固定：**左→右、上→下、右→左、下→上**
     每一段走完，对应的边界要立刻收缩（top += 1 / right -= 1 / bottom -= 1 / left += 1）
  4. 每段是「填完一整行/列」，用 range(left, right + 1) 这种**左闭右闭**的写法
     （跟 #704 二分的区间约定同一个道理，别混）
  5. n 为奇数时，最后中心那一个格子没人填，要单独补上
  6. 边界变量每圈都在变，别拿「数组长度」和「当前下标」共用一个变量
     （#977 你踩过 4 次的坑）

思路：模拟—— 维护四个边界，一圈一圈往里收，每格填一个递增的数 → O(n²)

Idea:
  和 2026-10-11 做的 #54 螺旋矩阵是**同一套骨架**，只是方向相反：
    #54 = 读：矩阵已有数字，按螺旋顺序 append 到 result
    #59 = 写：矩阵是空的，按螺旋顺序往里填 1..n²
  四个边界 top / bottom / left / right，一圈走四段（左→右、上→下、右→左、下→上），
  每走完一段就把对应边界收一格；每段之后要 break 检查，防止只剩一行/一列时被重复走。
  每格只做两件事：matrix[行][列] = num，然后 num += 1。

  ⚠️ 建矩阵必须用列表推导式 [[0] * n for _ in range(n)]，
     不能用 [[0] * n] * n —— 乘法只造一个列表再复制引用，
     n 行其实是同一个列表（id 相同），写 matrix[0][0] 会连带改掉所有行，
     结果后写的数把先写的挤掉（n=2 实测得到 [[4,3],[4,3]]，1 和 2 丢失）。

Complexity:
  Time: O(n²) —— n² 个格子，每个恰好填一次
  Space: O(n²) —— 结果矩阵本身

Submission Log:
  2026-12-12: 首次提交 AC（代码由 Claude 写，用户负责理解 + 提交）。
              本题不是新套路，是 #54 的读写反转，骨架完全照搬 0020SpiralMatrix.py。
              讲解重点：二维数组为什么不能用乘法建（引用 vs 内容）。
"""


class Solution(object):
    def generateMatrix(self, n):
        # 第 0 步：造一张 n×n 的空表（必须用列表推导式，每行独立）
        matrix = [[0] * n for _ in range(n)]

        # 四个边界 + 下一个要填的数
        top, bottom = 0, n - 1
        left, right = 0, n - 1
        num = 1

        # 一圈一圈往里收，直到 n² 个数全填完
        while num <= n * n:
            # ① 左→右：行号固定为 top，列号 j 从 left 走到 right
            for j in range(left, right + 1):
                matrix[top][j] = num
                num += 1
            top += 1
            if top > bottom:
                break

            # ② 上→下：列号固定为 right，行号 j 从 top 走到 bottom
            for j in range(top, bottom + 1):
                matrix[j][right] = num
                num += 1
            right -= 1
            if left > right:
                break

            # ③ 右→左：行号固定为 bottom，列号 j 从 right 倒着走到 left
            for j in range(right, left - 1, -1):
                matrix[bottom][j] = num
                num += 1
            bottom -= 1
            if top > bottom:
                break

            # ④ 下→上：列号固定为 left，行号 i 从 bottom 倒着走到 top
            for i in range(bottom, top - 1, -1):
                matrix[i][left] = num
                num += 1
            left += 1

        return matrix
