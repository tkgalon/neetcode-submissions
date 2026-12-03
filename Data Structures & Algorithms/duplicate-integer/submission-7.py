class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_nums = {}

        for i in nums:
            if i in dict_nums:
                dict_nums[i] += 1
                continue
            dict_nums[i] = 1

        for count in dict_nums.values():
            if count > 1:
                return True
            
        return False