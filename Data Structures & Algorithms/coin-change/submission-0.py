class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        cache = [-1] * (amount + 1)
        
        def helper(i):
            if i == 0:
                return 0
            if cache[i] != -1:
                return cache[i]

            best = float('inf')
            for coin in coins:
                if coin <= i:
                    best = min(best, 1 + helper(i - coin))
            
            cache[i] = best
            return best

        out = helper(amount)
        if out == float('inf'):
            return -1
        return out

            
        