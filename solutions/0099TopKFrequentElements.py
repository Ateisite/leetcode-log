"""
347. 前 K 个高频元素 (Top K Frequent Elements)
https://leetcode.cn/problems/top-k-frequent-elements/
难度：Medium　专题：栈和队列（第 7 题）—— 栈和队列专题最后一题

题目要求：
  给你一个整数数组 nums 和一个整数 k，请你返回其中出现频率前 k 高的元素。
  你可以按 任意顺序 返回答案。

示例：
  输入：nums = [1,1,1,2,2,3], k = 2
  输出：[1,2]
  输入：nums = [1], k = 1
  输出：[1]

约束：
  - 1 <= nums.length <= 10^5
  - k 的取值范围是 [1, 数组中不相同的元素的个数]
  - 题目数据保证答案唯一，换句话说，数组中前 k 个高频元素的集合是唯一的

进阶：你所设计算法的时间复杂度 必须 优于 O(n log n) ，其中 n 是数组大小。

名词先搞清楚：
  - 堆（优先队列）：一种能快速拿出「最值」的结构。小顶堆每次拿最小的，大顶堆每次拿最大的。
    Python 里用 heapq，默认是**小顶堆**（heappush 压入、heappop 弹出最小值）。
  - 这题为什么用小顶堆：要留「频率最高的 k 个」，就用小顶堆当"门槛"——
    堆里只留 k 个，堆顶是这 k 个里频率**最低**的那个。
    新来一个频率更高的，就把堆顶（最低的）挤掉。

易错点（自己写时对照）：
  1. 先用字典统计每个数的频率：for x in nums: count[x] = count.get(x, 0) + 1
  2. 维护一个**大小为 k** 的小顶堆，堆里放 (频率, 数字) 二元组
     - 每次 heappush
     - 如果 len(heap) > k，就 heappop 弹出堆顶（频率最低的）
  3. 比较的是频率（元组第一个元素），不是数字大小
  4. 循环结束后堆里剩的正好是 k 个高频元素，把每个二元组的第二个元素取出来：[x[1] for x in heap]
  5. 想 O(n log k) 就用堆；直接 sorted(count, key=count.get, reverse=True)[:k] 也行但不是进阶要求

思路：
  字典统计频率 → 小顶堆只保留 k 个（多了就弹出最小的）→ 收集堆里 k 个数字

Complexity:
  Time: O(n log k)　统计 O(n)，每个元素进堆出堆 O(log k)
  Space: O(n)　频率字典
"""

import heapq


class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        count = {}
        for x in nums:
            count[x] = count.get(x, 0) + 1

        heap = []
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)

        return [x[1] for x in heap]
