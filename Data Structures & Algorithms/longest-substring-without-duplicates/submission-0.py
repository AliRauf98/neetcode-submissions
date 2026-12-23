class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        j = 0
        best = 0
        seen = {}

        while j < len(s):
            if s[j] in seen and seen[s[j]] >= i:
                i = seen[s[j]] + 1
            seen[s[j]] = j
            best = max(best, j - i + 1)
            j += 1
        return best
