class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        out = []

        for word in strs:
            anag = {}
            for ch in word:
                anag[ch] = anag.get(ch, 0) + 1

            key = tuple(sorted(anag.items()))

            if key not in seen:
                seen[key] = [word]
            else:
                seen[key].append(word)
        
        for key in seen:
            out.append(seen[key])

        return out

