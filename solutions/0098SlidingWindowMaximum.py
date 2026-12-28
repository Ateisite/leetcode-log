"""
239. 滑动窗口最大值 (Sliding Window Maximum)
https://leetcode.cn/problems/sliding-window-maximum/
难度：Hard　专题：栈和队列（第 6 题）

题目要求：
  给你一个整数数组 nums，有一个大小为 k 的滑动窗口从数组的最左侧移动到最右侧。
  你只可以看到在滑动窗口内的 k 个数字，滑动窗口每次只向右移动一位。
  返回滑动窗口中的最大值（每个位置一个，共 len(nums) - k + 1 个）。

示例：
  输入：nums = [1,3,-1,-3,5,3,6,7], k = 3
  输出：[3,3,5,5,6,7]
  解释：
    窗口位置                      最大值
    [1  3  -1] -3  5  3  6  7       3
     1 [3  -1  -3] 5  3  6  7       3
     1  3 [-1  -3  5] 3  6  7       5
     1  3  -1 [-3  5  3] 6  7       5
     1  3  -1  -3 [5  3  6] 7       6
     1  3  -1  -3  5 [3  6  7]      7
  输入：nums = [1], k = 1
  输出：[1]

约束：
  - 1 <= nums.length <= 10^5
  - -10^4 <= nums[i] <= 10^4
  - 1 <= k <= nums.length

名词先搞清楚：
  - 双端队列 deque：两头都能进出的队列。
    Python 在 collections 里：from collections import deque
    d.append(x) 队尾进；d.pop() 队尾出；d.popleft() 队头出；d[0] 队头、d[-1] 队尾。
  - 单调队列（单调递减）：队列里只放下标，并且这些下标对应的 nums 值从队头到队尾
    是「从大到小」的。于是队头永远是当前窗口里的最大值。
    类比：排队时，新来的如果是大块头，会把前面比它矮的都挤走（因为他们永远当不了老大了，
    而且新来的比他们晚过期）；真正过期的老元素从队头离开。

易错点（自己写时对照）：
  1. 队列里存的是**下标**，不是值 —— 既要靠下标算有没有滑出窗口，也要 nums[下标] 来比大小
  2. 窗口右端走到 i 时，左边界是 i - k + 1；队头下标 < i - k + 1 就说明它已过期 → popleft
  3. 入队前：从队尾往前把对应值 <= nums[i] 的下标都 pop 掉（它们被 i 压住，不可能再当窗口最大值）
  4. 再 append 当前下标 i
  5. 窗口没满 k 个（i < k - 1）时不要往结果里加；i >= k - 1 才收集 nums[q[0]]
  6. 暴力每窗扫一遍是 O(n*k)，n = k = 10^5 时 10^10 会超时 → 单调队列每个下标进出各一次，O(n)

思路：
  res = []；q = deque()
  - 从左到右扫下标 i：
      1. 清过期：若 q[0] < i - k + 1 → popleft
      2. 压矮个：若 q 非空且 nums[q[-1]] <= nums[i] → pop，直到队尾比 nums[i] 大
      3. 把 i 加进队尾
      4. 若 i >= k - 1 → res.append(nums[q[0]])
  - 返回 res

Complexity:
  Time: O(n)　每个下标最多入队一次、出队一次
  Space: O(k)　单调队列最多存 k 个下标（外加输出数组）
"""

from collections import deque


class Solution(object):
    def maxSlidingWindow(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        q = deque()
        res = []
        for i, x in enumerate(nums):
            # 1. 队头过期：下标已在窗口左边界 i-k+1 左边 → 从队头弹出
            if q and q[0] < i - k + 1:
                q.popleft()
            # 2. 压矮个：队尾对应值 <= x 的永远当不了最大值了 → 从队尾弹出
            while q and nums[q[-1]] <= x:
                q.pop()
            # 3. 当前下标入队尾
            q.append(i)
            # 4. 窗口凑满 k 个才开始收集，队头就是当前窗口最大值
            if i >= k - 1:
                res.append(nums[q[0]])
        return res
