# 1. Nhập 2 số a, b trên cùng một dòng
a, b = map(int, input().split())

# 2. Kiểm tra điều kiện b = 0
if b == 0:
    print(0)
else:
    # 3. Thực hiện các phép tính
    tong = a + b
    hieu = a - b
    tich = a * b
    
    # Phép chia lấy kết quả thực, định dạng 2 số sau dấu phẩy
    thuong = f"{a / b:.2f}"
    
    # Phép chia lấy dư
    chia_du = a % b

    # 4. In tất cả kết quả trên 1 dòng, cách nhau bởi khoảng trắng
    print(tong, hieu, tich, thuong, chia_du)