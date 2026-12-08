class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # seen = {}

        # loop through nums list
        # for each num in nums i want to do seen[n] = idx
        # in each for check we will do if target - num in seen:
        # return idx, seen[target - num], will return the index.

        # O(n) time complexity where n is len of nums
        # O(n) spacve complexity
        seen = {}

        for idx, num in enumerate(nums):
            if target - num in seen:
                return [seen[target - num], idx]
            seen[num] = idx