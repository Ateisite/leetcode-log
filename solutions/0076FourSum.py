"""
# 18 四数之和 (Medium)
题目：nums 中找四个数之和等于 target 的所有不重复四元组
示例：nums=[1,0,-1,0,-2,2], target=0
     → [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
思路：排序 + 双层 for + 双指针（#15 三数之和外面再套一层）
易错点：
  - 四层去重都不能漏：i、j、left、right 各自要跳过重复值
  - 找到答案后是 left += 1 和 right -= 1 同时移动，再各自跳过重复
  - 剪枝：排序后 nums[i]+nums[i+1]+nums[i+2]+nums[i+3] > target 可 break
  - 第一层 i 的去重：i > 0 and nums[i] == nums[i-1] → continue
  - 第二层 j 的去重：j > i+1 and nums[j] == nums[j-1] → continue
复杂度：O(n³)
"""


class Solution(object):
    def fourSum(self, nums, target):
        nums.sort()
        n = len(nums)
        result = []

        for i in range(n - 3):
            # 剪枝 1：最小的四个加起来都超过 target，后面不可能有解
            if nums[i] + nums[i + 1] + nums[i + 2] + nums[i + 3] > target:
                break
            # 剪枝 2：当前 i 配上最大的三个仍不够 target，换下一个 i
            if nums[i] + nums[n - 1] + nums[n - 2] + nums[n - 3] < target:
                continue
            # 第一层去重
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, n - 2):
                # 第二层去重
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                left, right = j + 1, n - 1
                while left < right:
                    total = nums[i] + nums[j] + nums[left] + nums[right]
                    if total == target:
                        result.append([nums[i], nums[j], nums[left], nums[right]])
                        # 找到后两边同时收缩，并跳过重复元素
                        left += 1
                        right -= 1
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
                        while left < right and nums[right] == nums[right + 1]:
                            right -= 1
                    elif total < target:
                        left += 1
                    else:
                        right -= 1

        return result
