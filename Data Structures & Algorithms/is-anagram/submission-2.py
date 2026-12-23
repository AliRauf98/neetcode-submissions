class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        h1 = {}
        h2 = {}
        
        if len(s) != len(t):
            return False

        for i in range(len(s)):
            if s[i] not in h1:
                h1[s[i]] = 0
            else:
                h1[s[i]] = h1[s[i]] + 1
        
        for j in range(len(t)):
            if t[j] not in h2:
                h2[t[j]] = 0
            else:
                h2[t[j]] = h2[t[j]] + 1

        for ch in h1:
            if ch not in h2:
                return False
            elif h1[ch] != h2[ch]:
                return False

        return True