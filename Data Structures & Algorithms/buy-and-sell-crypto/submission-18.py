class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mi = float('inf')
        best = 0

        for p in prices:
            if p < mi:
                mi = p
            else:
                best = max(best, p - mi)
            
        return best
        
                
            