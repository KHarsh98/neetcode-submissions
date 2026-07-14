class TimeMap:

    def __init__(self):
        self.keys = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keys:
            self.keys[key] = []
        self.keys[key].append([value, timestamp])
        
        


    def get(self, key: str, timestamp: int) -> str:
        
        ans = ""

        if key not in self.keys:
            return ans
        values = self.keys[key]

        l, r = 0, len(values)-1

        while l <= r:
            mid = (l+r)//2

            if values[mid][1] <= timestamp:
                ans = values[mid][0]
                l = mid+1
            else:
                r = mid-1

        return ans





        
        
