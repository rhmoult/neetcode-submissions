# L: Given nums, return output where output[i] is the product of all nums else except nums[i].
# E: nums = [2,3,4] output = [12,8,6]
# B: Precalculate the product of all numbers, then put that value divided by num[i] in output[i].
# O: Precalculate and memoize the prefix and suffix products for each index.  Multiply the prefix and suffix products.
# W: Bucket array: [2[1,12], 3[2,4],4[6,1]]
# I:
# T:
# Z

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * (len(nums))
        
        # First do the pre-calculations from left-to-right
        prefix = output[0]
        for i in range(1, len(nums)): 
            output[i] = prefix * nums[i-1]
            prefix = output[i]

        # Next do the post-calculations from right-to-left
        postfix = 1

        for i in range(len(nums) - 1, -1, -1):
            output[i] = postfix * output[i]
            postfix = nums[i] * postfix

        #for i in range(len(nums), 0 -1):
        #    if i == len(nums):
        #        output[i] = postfix * nums[i]
        #    else:
        #        output[i] = postfix * output[i]
        #    postfix = num[i+1]
        
        # Set up the output and return
        return output