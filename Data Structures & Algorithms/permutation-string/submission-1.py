class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        check = {}
        target = {}

        for c in s1:
            target[c] = target.get(c, 0) + 1

        for right in range(len(s2)):
            c_right = s2[right]
            check[c_right] = check.get(c_right, 0) + 1

            while right - left + 1 > len(s1):
                c_left = s2[left]
                check[c_left] -= 1

                if check[c_left] == 0:
                    del check[c_left]

                left += 1
                
            if right - left + 1 == len(s1) and check == target:
                return True

        return False           