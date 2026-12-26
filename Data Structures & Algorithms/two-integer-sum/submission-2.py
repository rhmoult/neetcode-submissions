# LEBOWITZ

# Listen
# Example
# Brute Force
# Optimize
# Work Through
# Implement
# Test
# Z-done

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Brute force
            # Create a dict.
            # For each item in n_list,
            # Calculate intermediate_target: target - item = intermediate_target.
            # Is k: intermediate_target in the dict? 
                # If item not in d, add k: item, v: index to dict
                # If so, return intermediate_target_index plus current index.  
        # Optimize:
            # Not yet
        myDict = {}
        for ind, num in enumerate(nums):
            intermediate_target = target - num
            if intermediate_target not in myDict:
                myDict[num] = ind
            else:
                return [myDict[intermediate_target], ind]