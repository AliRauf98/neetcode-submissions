class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}

        for i, val in enumerate(nums):
            seen[val] = seen.get(val, 0) + 1
            if seen[val] >= 2:
                return True
        return False