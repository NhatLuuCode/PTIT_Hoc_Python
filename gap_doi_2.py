# 1. Đọc dòng đầu tiên để biết có bao nhiêu bộ test
so_bo_test = int(input())

# 2. Dùng vòng lặp để xử lý từng bộ test
for _ in range(so_bo_test):
    # Đọc số N của test case hiện tại
    n = int(input())
    
    # In ra kết quả ngay lập tức
    print(n * 2)