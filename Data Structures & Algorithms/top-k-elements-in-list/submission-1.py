class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():
            freq[c].append(n)

        res = []

        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res


        
# LEBOWITZ
# L: We will input an array and an integer k; we need to return the k most frequent elements within the array.
# E: [1,2,2,3,3,3], k = 2
# B: Need a list of k items to hold the k most frequent els
# Create a dictionary to hold the count of each item.  Create a bucket list to contain the values by frequency.  Use an array to select the top k items.
