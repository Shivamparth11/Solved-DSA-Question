class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n= len(nums)
        count= 0
        count1 = 0
        for i in range(n):
            if(count==0):
                el = nums[i]
                count = 1
            elif(nums[i]==el):
                count+=1
            else:
                count-=1
        for i in range(n):
            if(nums[i]==el):
                count1 += 1
        if(count1 > n/2):
            return el
        return -1