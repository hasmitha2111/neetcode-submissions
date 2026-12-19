class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        
        
        c=0
        for i in nums:
            if i == 0:
                c = c+1
            else:
                product = product * i
        if c > 1:
            return [0] * len(nums)
        out = [0] * len(nums)
        for i in range(0,len(nums)):
            if nums[i]==0:
                out[i] = product
            elif c>=1:
                out[i] = 0
            else:
                out[i] = product//nums[i]
        return out

        