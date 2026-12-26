class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        out = []

        for num in nums:
            seen[num] = seen.get(num, 0) + 1
        
        for i in range(k):
            mx_key = max(seen, key=seen.get)
            out.append(mx_key)
            seen.pop(mx_key)
        
        return out