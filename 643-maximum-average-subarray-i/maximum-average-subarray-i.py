class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        avg=sum(nums[:k])
        maxi=avg
        for i in range(k,len(nums)):
            avg+=nums[i]
            avg-=nums[i-k]
            maxi=max(avg,maxi)
        return maxi/k
        