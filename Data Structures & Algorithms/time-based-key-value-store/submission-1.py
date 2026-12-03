class TimeMap:

    def __init__(self):
        self.d = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.d:
            self.d[key] = []
        self.d[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        # edge no key in dict
        if key not in self.d:
            return ""

        latest = None
        l, r = 0, len(self.d[key]) - 1

        # edge, ts is lower than min ts 
        if timestamp < self.d[key][0][0]:
            return ""

        while l <= r:
            m = (l + r) // 2
            # less than m, go left
            if timestamp < self.d[key][m][0]:
                r = m - 1
            elif timestamp >= self.d[key][m][0]:
                latest = self.d[key][m][1]
                l = m + 1
        return latest
        