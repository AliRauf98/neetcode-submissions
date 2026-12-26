class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            seen[num] = seen.get(num, 0) + 1
        for num, frq in seen.items():
            print(num, frq)
            freq[frq].append(num)
        
        out = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                out.append(num)
                if len(out) == k:
                    return out
