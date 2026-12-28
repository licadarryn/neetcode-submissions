class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        top, bottom = 0, m - 1
        left, right = 0, n - 1

        while top <= bottom:
            mid = top + (bottom - top) // 2

            if target < matrix[mid][0]:
                bottom = mid - 1
            elif target > matrix[mid][-1]:
                top = mid + 1
            else:
                while left <= right:
                    center = left + (right - left) // 2
                    if target == matrix[mid][center]:
                        return True
                    elif target > matrix[mid][center]:
                        left = center + 1
                    else:
                        right = center - 1
                return False
              
        return False 