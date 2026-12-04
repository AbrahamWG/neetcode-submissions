class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # Core logic:
        # sort first
        # if end si <= start, merge
        # else, append, change curr to new interval

        intervals = sorted(intervals, key=lambda item: item[0])

        res = []
        prev = None
        for i in intervals:
            if not prev:
                prev = i
                continue
            # merge
            if prev[1] >= i[0]:
                prev = [min(prev[0], i[0]), max(prev[1], i[1])]
            # dont merge, add prev to res
            else:
                res.append(prev)
                prev = i

        res.append(prev)
        return res