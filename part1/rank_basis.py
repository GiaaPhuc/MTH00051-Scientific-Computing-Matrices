from gaussian import gaussian_eliminate

def rank_and_basis(A):
    """Tính hạng và tìm cơ sở các không gian cột, dòng[cite: 115]."""
    n = len(A)
    m = len(A[0])
    M, _ = gaussian_eliminate(A, [0]*n)
    
    pivot_cols = []
    for i in range(n):
        for j in range(m):
            if abs(M[i][j]) > 1e-12:
                pivot_cols.append(j)
                break
    
    rank = len(pivot_cols) [cite: 82]
    row_basis = [row for row in M if any(abs(val) > 1e-12 for val in row)] [cite: 85]
    col_basis = [[A[i][j] for i in range(n)] for j in pivot_cols] [cite: 84]
    
    return rank, row_basis, col_basis