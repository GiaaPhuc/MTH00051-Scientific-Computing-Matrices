import math

def diagonalize(A, eps=1e-10, max_iter=100):
    """
    Chéo hóa ma trận đối xứng bằng thuật toán Jacobi.
    Trả về: P (ma trận vector riêng), D (ma trận đường chéo).
    """
    n = len(A)
    P = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    D = [row[:] for row in A]

    for _ in range(max_iter):
        # Tìm phần tử ngoài đường chéo lớn nhất
        max_val = 0
        p, q = 0, 1
        for i in range(n):
            for j in range(i + 1, n):
                if abs(D[i][j]) > max_val:
                    max_val = abs(D[i][j])
                    p, q = i, j
        
        if max_val < eps: break

        # Tính góc quay Jacobi theta
        if abs(D[p][p] - D[q][q]) < eps:
            theta = math.pi / 4
        else:
            theta = 0.5 * math.atan(2 * D[p][q] / (D[p][p] - D[q][q]))

        c, s = math.cos(theta), math.sin(theta)

        # Cập nhật P và D qua phép quay
        for i in range(n):
            # Cập nhật ma trận vector riêng P
            temp_p = P[i][p]
            P[i][p] = c * temp_p + s * P[i][q]
            P[i][q] = -s * temp_p + c * P[i][q]

        # Cập nhật các phần tử của D
        d_pp, d_qq = D[p][p], D[q][q]
        D[p][p] = c*c*d_pp + s*s*d_qq + 2*s*c*D[p][q]
        D[q][q] = s*s*d_pp + c*c*d_qq - 2*s*c*D[p][q]
        D[p][q] = D[q][p] = 0.0

        for i in range(n):
            if i != p and i != q:
                d_ip, d_iq = D[i][p], D[i][q]
                D[i][p] = D[p][i] = c * d_ip + s * d_iq
                D[i][q] = D[q][i] = -s * d_ip + c * d_iq

    final_D = [[D[i][i] if i == j else 0.0 for j in range(n)] for i in range(n)]
    return P, final_D