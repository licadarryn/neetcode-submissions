class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        ans = 1
        
        while low <= high:
            mid = low + (high - low) // 2
            hours = 0

            for p in piles: 
                hours += p // mid
                if p % mid != 0:
                    hours += 1

            if hours <= h: 
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans 