# Runtime: 1 ms (Top 71.60%) | Memory: 19.60 MB (Top 27.16%)

class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:

        ans, prev = events.pop(0)               # <-- 1)
        mx = prev

        for pusher, time in events:             # <-- 2)
            diff = time - prev

            if diff > mx:                       # <-- 3)
                mx, ans = diff, pusher

            elif diff == mx and pusher < ans:   # <-- 4)
                ans = pusher

            prev = time                         # <-- 5)

        return ans                              # <-- 6)
