class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}

        def dfs(x):
            if x == 0:
                return 0
            if x < 0:
                return float('inf')
            if x in cache:
                return cache[x]
            ret = 1 + min(dfs(x-c) for c in coins)
            cache[x] = ret
            return ret
        
        res = dfs(amount)
        return -1 if res >= float('inf') else res