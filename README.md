# MTH00051: SCIENTIFIC COMPUTING - MATRICES PROJECT

---

## 📖 1. Giới thiệu Đồ án

Đồ án này tập trung vào việc hiện thực hóa các thuật toán Đại số tuyến tính nền tảng phục vụ cho Tính toán khoa học. Điểm đặc biệt của dự án là **toàn bộ các giải thuật cốt lõi (Core Algorithms) được viết bằng ngôn ngữ Python thuần (Pure Python)**.

Nhóm cam kết không sử dụng bất kỳ hàm giải sẵn nào từ các thư viện tối ưu như `numpy.linalg`, `scipy` hay `sympy` cho các phép toán tính định thức, nghịch đảo, phân rã hay giải hệ phương trình. Các thư viện này chỉ đóng vai trò là "Ground Truth" để đối chiếu và đánh giá sai số.

---

## 📂 2. Cấu trúc và Chi tiết mã nguồn

### 📂 `part1/`: Các phép biến đổi cơ bản

- **`gaussian.py`**:
  - Thực hiện khử Gauss với chiến lược **Partial Pivoting** (chọn phần tử chốt lớn nhất trên cột) để giảm thiểu sai số làm tròn.
  - Hàm `back_substitution`: Giải hệ tam giác trên sau khi khử.
- **`determinant.py`**: Tính $det(A)$ thông qua quá trình khử Gauss. Lưu ý việc đổi dấu định thức khi thực hiện hoán vị dòng ($(-1)^s$).
- **`inverse.py`**: Tìm ma trận nghịch đảo $A^{-1}$ bằng thuật toán **Gauss-Jordan elimination** trên ma trận tăng cường $[A|I]$.
- **`rank_basis.py`**: Đưa ma trận về dạng bậc thang dòng (RREF) để xác định hạng và tìm cơ sở của không gian cột/dòng.

### 📂 `part2/`: Phân rã và Diễn họa (Visualization)

- **`decomposition.py`**: Hiện thực hóa **Phân rã LU** theo thuật toán Doolittle. Đây là tiền đề để giải các hệ phương trình lặp lại với chi phí thấp.
- **`diagonalization.py`**: Chéo hóa ma trận $A = PDP^{-1}$ sử dụng **Thuật toán Jacobi**. Thuật toán này lặp để triệt tiêu các phần tử ngoài đường chéo bằng các phép quay trực giao.
- **`manim_scene.py`**: Sử dụng thư viện **Manim (Math Animation)** để tạo video diễn họa quá trình biến đổi ma trận. Đây là phần trình bày trực quan giúp hiểu rõ cơ chế của LU Decomposition.

### 📂 `part3/`: Hệ phương trình lớn & Benchmark

- **`solvers.py`**: Hiện thực phương pháp lặp **Gauss-Seidel**. Phương pháp này tối ưu về bộ nhớ hơn so với các phương pháp trực tiếp khi xử lý ma trận thưa hoặc ma trận kích thước lớn.
- **`benchmark.py`**: Script đo đạc hiệu năng thực tế. Thực hiện chạy 5 lần trên mỗi kích thước $n \in \{50, 100, 200, 500\}$ để lấy thời gian thực thi trung bình.
- **`analysis.ipynb`**: File báo cáo thực nghiệm. Bao gồm:
  - Vẽ đồ thị so sánh thực nghiệm với độ phức tạp lý thuyết $O(n^3)$.
  - Phân tích ma trận **Hilbert** - minh chứng cho sự mất ổn định của các hệ phương trình có số điều kiện (Condition Number) lớn.

---

## 🛠 3. Hướng dẫn cài đặt môi trường

### Yêu cầu hệ thống:

- Python 3.10 trở lên.
- (Tùy chọn) Một bản phân phối LaTeX (như MiKTeX hoặc TeX Live) và FFmpeg để render video Manim.

### Cài đặt thư viện:

Mở terminal tại thư mục gốc dự án và chạy:

```bash
pip install -r requirements.txt
```
