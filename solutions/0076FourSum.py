"""
# 18 四数之和 (Medium)
题目：nums 中找四个数之和等于 target 的所有不重复四元组
示例：nums=[1,0,-1,0,-2,2], target=0
     → [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]

思路：#15 外面套一层 for，其他一模一样
"""


class Solution(object):
    def fourSum(self, nums, target):
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n-3):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            for j in range(i+1,n-2):
                if j > i+1 and nums[j] == nums[j-1]:
                    continue
                left, right = j + 1, n-1
                while left < right:
                    s = nums[i] + nums[j] + nums[left] + nums[right]
                    if s < target:
                        left += 1
                    elif s > target:
                        right -= 1 
                    elif s == target:
                        res.append([nums[i], nums[j], nums[left], nums[right]] )
                        while left < right and nums[left+1] == nums[left]: left += 1
                        while left < right and nums[right-1] == nums[right]:right -= 1
                        left += 1
                        right -= 1
        return res


