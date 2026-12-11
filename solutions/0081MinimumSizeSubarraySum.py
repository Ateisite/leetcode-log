"""
#209 长度最小的子数组 (Minimum Size Subarray Sum)
https://leetcode.cn/problems/minimum-size-subarray-sum/

题目要求：
  给定一个含有 n 个**正整数**的数组 nums 和一个正整数 target，
  找出该数组中「和 >= target」的长度最小的**连续子数组**，
  返回它的长度；不存在就返回 0。

示例：
  输入：target = 7, nums = [2,3,1,2,4,3]
  输出：2（子数组 [4,3] 的和是 7，长度 2 最短）

  输入：target = 11, nums = [1,1,1,1,1,1,1,1]
  输出：0（所有元素加起来才 8，凑不够）

易错点：
  1. 注意是**连续**子数组，不能跳着挑元素
  2. 暴力做法（两重 for 枚举所有区间）是 O(n²)，题目想要 O(n)
  3. 滑动窗口：right 往右扩，sum 累加；
     窗口长度 = right - left + 1
  4. 一旦 sum >= target，就用 **while**（不是 if）不断把 left 右移、sum 减掉，
     因为缩一次之后可能还满足条件，要继续缩
  5. 最小长度初始值设成一个大数（float('inf') 或 len(nums)+1），
     最后如果没被更新过就 return 0
  6. 题目说 nums 全是**正整数** —— 这是滑动窗口成立的前提
     （如果有负数，窗口扩大 sum 不一定变大，方法就失效了）

思路：滑动窗口（右指针扩张，左指针收缩）→ O(n)

Idea:
  窗口 = left 和 right 框住的一段连续元素，长度 = right - left + 1。
  暴力是「每换一组 (left, right) 就把整段重加一遍」，O(n²)。
  滑动窗口省掉的正是重复相加：窗口右移一格时中间的元素一个没动，
  只有右端进来一个（sum += nums[right]）、左端走掉一个（sum -= nums[left]），
  每次移动只要 2 次加减法。
  因为 left 和 right 都**只往右走、从不回头**，每个元素一生最多进出窗口各一次，
  总共 2n 次加减法 → O(n)。

  循环结构：
    for right in range(len(nums)):      # right 一路往右扩
        sum += nums[right]
        while sum >= target:             # 当前窗口合格吗？合格就记 + 缩
            min_len = min(min_len, right - left + 1)
            sum -= nums[left]
            left += 1

Complexity:
  Time: O(n) —— left 和 right 各走一遍，每个元素进出窗口各一次
  Space: O(1) —— 只用了几个变量

Submission Log:
  2026-12-11: 首次提交 AC（框架由 Claude 给，两处关键空格自己填）。
              踩坑 1：while 写成 sum > target，漏掉「刚好等于 target」的合格窗口
              （target=4, nums=[1,4,4] 会漏掉长度 1 的 [4]）
              踩坑 2：min_len = right-left+1 直接覆盖，没取 min，
              后面遇到的更长窗口会把之前更短的答案冲掉
              提醒：变量名 sum 会盖住内置函数 sum()，习惯上叫 total / cur 更好
"""


class Solution(object):
    def minSubArrayLen(self, target, nums):
        # 三个变量
        sum = 0                    # 当前窗口的和
        left = 0                   # 窗口左端
        min_len = float('inf')     # 目前见过最短的合格窗口长度

        # 第 1 步：right 一路往右，每走一格把新元素加进窗口
        for right in range(len(nums)):
            sum += nums[right]

            # 第 2~4 步：够大就缩，缩完再判断，直到不够大为止
            while sum >= target:
                # 记下当前这个合格窗口的长度（想清楚写什么）
                min_len = min(min_len,right - left + 1)
                # 把最左边那个数踢出窗口
                sum -= nums[left]
                left += 1

        # 一个合格窗口都没找到过 → 返回 0
        return 0 if min_len == float('inf') else min_len
