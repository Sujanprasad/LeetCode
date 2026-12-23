class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        seen=set()
        d=0

        for i in nums:
            if i in seen :
                d=i
            seen.add(i)

        for i in range(1,len(nums)+1):
            if i not in seen:
               return [d,i]