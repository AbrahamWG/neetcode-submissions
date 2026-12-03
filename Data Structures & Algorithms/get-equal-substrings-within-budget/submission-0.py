class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        budget = 0
        best = 0
        l = 0
        for r in range(len(s)): 
            budget += abs((ord(s[r])) - ord(t[r]))
            while budget > maxCost:
                budget -= abs((ord(s[l])) - ord(t[l]))
                l += 1
            best = max(best, (r - l + 1))
        return best