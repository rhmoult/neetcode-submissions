class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Create a dict 
        # Check the dict for current int
        # Target minus current int is key
        # If current int is a key, return value[1], key
        # Else add target minus current int to dict with [int,index] as key

        result = {}

        for index in range(0, len(nums)):
            item = nums[index]
            if item in result:
                returned_list = []
                index_of_first_num = result[item][1]
                returned_list.append(index_of_first_num)
                index_of_second_num = index
                returned_list.append(index_of_second_num)
                return returned_list
            result[(target - item)] = [item, index]
        