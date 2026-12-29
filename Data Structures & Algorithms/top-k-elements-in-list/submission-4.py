# LEBOWITZ

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Optimize: Bucket sort approach
        num_to_count = {} # Create a dict
        for n in nums:
            num_to_count[n] = num_to_count.get(n, 0) + 1 # Fill it with count of nums

        count_to_nums = [[] for i in range(len(nums) + 1)] # Create an array and fill with n+1 empty arrays
        for num, count in num_to_count.items():
            count_to_nums[count].append(num) # Append num into appropriate array based on the dict

        result = []
        for count in range(len(count_to_nums) - 1, 0, -1): # For each count, working backwards...
            for num in count_to_nums[count]: # Take the nums and append to result, which we will return
                result.append(num)
                if len(result) == k: # Stop when we have k results
                    return result
