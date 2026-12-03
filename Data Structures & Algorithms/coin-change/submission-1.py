class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # # top-down approach: recursion
        # cache = {}

        # def dfs(x):
        #     if x == 0:
        #         return 0
        #     if x < 0:
        #         return float('inf')
        #     if x in cache:
        #         return cache[x]
        #     ret = 1 + min(dfs(x-c) for c in coins)
        #     cache[x] = ret
        #     return ret
        
        # res = dfs(amount)
        # return -1 if res >= float('inf') else res

        # # time is O(n*k), space O(n), k coins and amount n

        # bottom-up approach: start at 0 build up, instead of 12    
        dp = [0] + [float('inf') for i in range(1, amount + 1)]

        for a in range(1, len(dp)):
            for c in coins:
                if c <= a:
                    dp[a] = min(dp[a], dp[a-c] + 1)
        return -1 if dp[amount] >= float('inf') else dp[amount]

        