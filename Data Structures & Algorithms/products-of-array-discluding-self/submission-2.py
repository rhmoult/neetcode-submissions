class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Prefix and postfix
        solution = [1] * len(nums)

        # Prefix
        prefix = 1
        for i, num in enumerate(nums):
            solution[i] *= prefix
            prefix *= num
            pass

        # Postfix
        postfix = 1
        for i, num in enumerate(reversed(nums)):
            solution[~i] *= postfix
            postfix *= num
            pass

        return solution
        