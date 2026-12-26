class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Either add each integer into a set and return true if fail
        # or sort and see if the number is equal to its predecessor
        mysort = sorted(nums)
        for i in range(1, len(mysort)):
            if mysort[i] == mysort[i-1]:
                return True 
        return False