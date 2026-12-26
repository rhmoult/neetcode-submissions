class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start = 0
        end = len(nums) - 1
        midPoint = self.getMidPoint(start, end)

        while start <= end:
            midPoint = self.getMidPoint(start, end)

            if target == nums[midPoint]:
                return midPoint
            if target < nums[midPoint]:
                end = midPoint - 1
            if target > nums[midPoint]:
                start = midPoint + 1
        return -1

    def getMidPoint(self, low, high):
        midPoint = (high + low) // 2
        return midPoint