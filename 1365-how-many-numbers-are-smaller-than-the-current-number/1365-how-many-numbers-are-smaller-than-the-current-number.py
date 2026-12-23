class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        a=[]
        for i in nums:
            c=0
            for j in nums:
                if j<i:
                    c+=1
            
            a.append(c)
        
        return a