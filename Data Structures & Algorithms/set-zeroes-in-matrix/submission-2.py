class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        '''
        1. Find if first_col and first_row have zeros
        2. Find rows and columns with zeros and overwrite in first_col and first_row
        3. Set all row and all col to zeros if any
        4. Set the first_row and first_col to zeros if 
        '''
        first_row = first_col = False
        m, n = len(matrix), len(matrix[0])
        for r in range(m):
            if matrix[r][0] == 0:
                first_col = True
                break
        for c in range(n):
            if matrix[0][c] == 0:
                first_row = True
                break
        for r in range(1, m):
            for c in range(1, n):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    matrix[r][0] = 0
        for r in range(1, m):
            for c in range(1, n):
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0
        if first_row:
            for c in range(n):
                matrix[0][c] = 0
        if first_col:
            for r in range(m):
                matrix[r][0] = 0

        