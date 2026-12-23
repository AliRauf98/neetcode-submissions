class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if nums[0] == target:
            return 0
        elif len(nums) == 1 and nums[0] != target:
            return -1
        
        m1 = len(nums) // 2
        if target < nums[m1]:
            print(nums[0:m1])
            out = self.search(nums[0:m1], target)
        elif target > nums[m1]:
            print(nums[m1:])
            out = self.search(nums[m1:], target)
        else:
            return m1

        if out != -1 and target > nums[m1]:
            out = out + m1
        return out