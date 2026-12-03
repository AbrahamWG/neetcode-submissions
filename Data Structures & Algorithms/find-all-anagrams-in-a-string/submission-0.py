class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        m = len(p)
        need = {}
        for c in p:
            need[c] = need.get(c, 0) + 1
        
        win = {}
        ret = []
        for r in range(len(s)):
            # add right letter
            win[s[r]] = win.get(s[r], 0) + 1
            # win too long
            if r >= m:
                left = s[r - m]
                win[left] -= 1
                if win[left] == 0:
                    del win[left]
            # win is size m, compare
            if win == need:
                ret.append(r - m + 1)
        return ret
