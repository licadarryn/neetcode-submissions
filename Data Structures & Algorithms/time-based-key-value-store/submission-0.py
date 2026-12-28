class TimeMap:

    def __init__(self):
        self.track = {}


    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.track:
            self.track[key] = []
        self.track[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.track:
            return "" 

        left, right =  0, len(self.track[key]) - 1
        ans = ""
        curr = self.track[key]

        while left <= right: 
            mid = left + (right - left) // 2

            if curr[mid][0] <= timestamp:
                ans = curr[mid][1]
                left = mid + 1
            else:
                right = mid - 1
            
        return ans 