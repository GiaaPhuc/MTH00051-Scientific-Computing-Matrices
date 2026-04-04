def lu_decomposition(A):
    """
    Phân rã LU (Doolittle Algorithm) thuần Python.
    A = L * U
    """
    n = len(A)
    # Khởi tạo L là ma trận đơn vị và U là ma trận không [cite: 148, 149]
    L = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    U = [[0.0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        # Tính các phần tử của ma trận tam giác trên U
        for k in range(i, n):
            sum_lu = sum(L[i][j] * U[j][k] for j in range(i))
            U[i][k] = A[i][k] - sum_lu

        # Tính các phần tử của ma trận tam giác dưới L [cite: 151, 179]
        for k in range(i + 1, n):
            if abs(U[i][i]) < 1e-12:
                raise ValueError("Ma trận không thể phân rã LU (U[i][i] gần bằng 0)")
            sum_lu = sum(L[k][j] * U[j][i] for j in range(i))
            L[k][i] = (A[k][i] - sum_lu) / U[i][i]
            
    return L, U