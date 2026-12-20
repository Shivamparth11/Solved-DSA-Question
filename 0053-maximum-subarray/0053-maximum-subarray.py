class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        maxi = min(nums)
        sum1 = 0
        for i in range(n):
            sum1 += nums[i]
            if(sum1 > maxi):
                maxi = sum1
            if(sum1 < 0):
                sum1 = 0
        return maxi