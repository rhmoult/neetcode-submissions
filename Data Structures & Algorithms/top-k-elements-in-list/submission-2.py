# LEBOWITZ

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Brute:
        # Create a dict that holds K: digit and V: quantity (increment on found)
        # Reverse k and v 
        # Edge case: What if quantity is the same on different keys?!?; value will be an array
        # We will test without the edge case for now
        # Return the k highest keys
        # Optimize: Not yet
        candidateDict = {}
        for num in nums:
            if num not in candidateDict:
                candidateDict[num] = 1
            else:
                candidateDict[num] += 1
    
        # Sort items by value (x[1]) in descending order
        sorted_items = sorted(candidateDict.items(), key=lambda x: x[1], reverse=True)
        return [item[0] for item in sorted_items[:k]]
    

        
