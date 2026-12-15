class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        maxFreq = 0
        left = 0
        best = 0

        for right in range(len(s)):
            c_right = s[right]
            count[c_right] = count.get(c_right, 0) + 1

            maxFreq = max(maxFreq, count[c_right])

            window_len = right - left + 1

            while window_len - maxFreq > k:
                c_left = s[left]
                count[c_left] -= 1
                left += 1
                window_len = right - left + 1

            best = max(best, window_len)

        return best