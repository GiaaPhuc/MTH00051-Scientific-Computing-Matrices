def gauss_seidel(A, b, x0=None, tol=1e-7, max_iter=1000):
    """
    Giải hệ Ax = b bằng phương pháp lặp Gauss-Seidel thuần Python.
    Điều kiện hội tụ: A chéo trội chặt.
    """
    n = len(A)
    if x0 is None:
        x0 = [0.0] * n
    
    x = list(x0)
    for k in range(max_iter):
        x_old = list(x)
        for i in range(n):
            # Công thức: x_i = (b_i - sum(a_ij * x_j_new) - sum(a_ij * x_j_old)) / a_ii
            sigma = sum(A[i][j] * x[j] for j in range(i))
            sigma += sum(A[i][j] * x_old[j] for j in range(i + 1, n))
            
            if abs(A[i][i]) < 1e-12:
                raise ValueError("Ma trận có phần tử trên đường chéo bằng 0.")
            
            x[i] = (b[i] - sigma) / A[i][i]
        
        # Kiểm tra điều kiện hội tụ (chuẩn vô cùng)
        diff = max(abs(x[i] - x_old[i]) for i in range(n))
        if diff < tol:
            return x, k + 1
            
    return x, max_iter