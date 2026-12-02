class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m, n = len(matrix), len(matrix[0])
        total = m * n
        res = []
        left, right = 0, n - 1
        top, bottom = 0, m - 1
        while len(res) < total:
            for c in range(left, right + 1):
                res.append(matrix[top][c])
            top += 1
            if len(res) == total:
                break
            for r in range(top, bottom + 1):
                res.append(matrix[r][right])
            right -= 1
            if len(res) == total:
                break
            for c in range(right, left - 1, - 1):
                res.append(matrix[bottom][c])
            bottom -= 1
            if len(res) == total:
                break
            for r in range(bottom, top - 1, - 1):
                res.append(matrix[r][left])
            left += 1
            
        return res