def determinant(A):
    """Tính định thức qua khử Gauss: det(A) = (-1)^s * tích đường chéo[cite: 77]."""
    try:
        U, _, s = gaussian_eliminate(A, [0]*len(A)) # b không quan trọng khi tính det
        det = (-1)**s
        for i in range(len(U)):
            det *= U[i][i]
        return det
    except ValueError:
        return 0 # Nếu không tìm được pivot, det = 0