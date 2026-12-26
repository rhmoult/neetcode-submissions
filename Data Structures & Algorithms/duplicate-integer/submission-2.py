# LEBOWITZ

# Listen
# Example
# Brute Force
# Optimize
# Work through
# Implement
# Test
# Z- Done

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Brute force
            # Walk through n:
            # Check count for each.  
            # If count > 1, terminate with False
            # Terminate with True
        # Optimize
            # Convert to set...
            # Return len(set) == len(list)
        numSet = set(nums)
        setAndListEqualLength = len(nums) == len(numSet)
        return not setAndListEqualLength