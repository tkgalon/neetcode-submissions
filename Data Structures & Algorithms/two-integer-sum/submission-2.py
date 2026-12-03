class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx_num = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in idx_num:
                return [idx_num[diff], i]
            idx_num[nums[i]] = i