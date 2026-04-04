def inverse(A):
    """Tìm ma trận nghịch đảo bằng Gauss-Jordan[cite: 80]."""
    n = len(A)
    # Tạo ma trận ghép [A | I]
    M = [A[i][:] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    
    # Quá trình khử Gauss-Jordan để đưa về RREF [cite: 60]
    for k in range(n):
        # Chọn phần tử chốt
        pivot_row = max(range(k, n), key=lambda i: abs(M[i][k]))
        M[k], M[pivot_row] = M[pivot_row], M[k]
        
        # Đưa pivot về 1 [cite: 62]
        pivot_val = M[k][k]
        for j in range(k, 2*n):
            M[k][j] /= pivot_val
            
        # Khử các phần tử ở cả trên và dưới pivot [cite: 63]
        for i in range(n):
            if i != k:
                factor = M[i][k]
                for j in range(k, 2*n):
                    M[i][j] -= factor * M[k][j]
                    
    # Tách lấy ma trận bên phải chính là A^-1
    return [row[n:] for row in M]