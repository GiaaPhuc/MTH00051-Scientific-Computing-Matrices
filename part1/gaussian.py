import math

def gaussian_eliminate(A, b):
    """
    Thực hiện khử Gauss với Partial Pivoting[cite: 88, 107].
    Trả về: Ma trận tam giác trên U, nghiệm x, và số lần hoán đổi dòng s.
    """
    n = len(A)
    # Tạo ma trận tăng cường M = [A|b] [cite: 90]
    M = [row[:] + [bv] for row, bv in zip(A, b)]
    s = 0  # Biến đếm số lần hoán đổi dòng [cite: 90]
    eps = 1e-9

    for k in range(n):
        # a. Tìm phần tử chốt lớn nhất (Partial Pivoting) [cite: 96]
        pivot_row = max(range(k, n), key=lambda i: abs(M[i][k]))
        
        if abs(M[pivot_row][k]) < eps:
            raise ValueError("Ma trận không khả nghịch hoặc hệ không có nghiệm duy nhất[cite: 96].")
            
        # b. Hoán đổi dòng [cite: 98]
        if pivot_row != k:
            M[k], M[pivot_row] = M[pivot_row], M[k]
            s += 1
            
        # c. Khử các phần tử phía dưới [cite: 99]
        for i in range(k + 1, n):
            factor = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= factor * M[k][j]
                
    # Tách ma trận U và vector c sau khi khử
    U = [row[:n] for row in M]
    c = [row[n] for row in M]
    
    # Gọi hàm thế ngược để tìm x
    x = back_substitution(U, c)
    return U, x, s

def back_substitution(U, c):
    """Giải hệ phương trình tam giác trên Ux = c[cite: 100, 110]."""
    n = len(U)
    x = [0] * n
    for i in range(n - 1, -1, -1):
        sum_ax = sum(U[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (c[i] - sum_ax) / U[i][i] [cite: 101]
    return x