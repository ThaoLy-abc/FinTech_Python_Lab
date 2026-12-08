# Bài 3: Sửa lỗi dữ liệu và Mutability

# Khai báo danh sách giá cổ phiếu
vnm_prices = [68000, 68500, 0, 69000, 70000]

# 1. Sửa giá phiên thứ 3 thành 68200
vnm_prices[2] = 68200

print("Danh sách sau khi sửa:", vnm_prices)

# 2. Cập nhật 2 giá phiên cuối bằng Slicing Assignment
vnm_prices[3:5] = [69500, 71000]

print("Danh sách sau khi cập nhật:", vnm_prices)

# 3. Kiểm tra giá phiên cuối
if vnm_prices[-1] >= 70000:
    print("CẢNH BÁO: Giá đã đạt mục tiêu Chốt lời!")
else:
    print("TIẾP TỤC NẮM GIỮ")