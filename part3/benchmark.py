import time
import random
from solvers import gauss_seidel

def generate_spd_matrix(n):
    """Tạo ma trận đối xứng xác định dương (SPD) để đảm bảo hội tụ."""
    matrix = [[random.uniform(0, 1) for _ in range(n)] for _ in range(n)]
    # A = M * M^T + n*I
    spd = [[0.0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                spd[i][j] += matrix[i][k] * matrix[j][k]
        spd[i][i] += n # Chéo trội hàng
    return spd

def run_benchmark():
    sizes = [50, 100, 200, 500] # n theo yêu cầu đồ án
    results = []

    for n in sizes:
        A = generate_spd_matrix(n)
        b = [random.uniform(1, 10) for _ in range(n)]
        
        start_time = time.time()
        # Chạy 5 lần lấy trung bình theo yêu cầu
        for _ in range(5):
            x, iters = gauss_seidel(A, b)
        end_time = time.time()
        
        avg_time = (end_time - start_time) / 5
        results.append((n, avg_time))
        print(f"Size {n}: {avg_time:.4f}s")
    
    return results