# Bài 1: Phân tích Danh mục Đầu tư

# 1. Khai báo danh sách tài sản
tai_san = [150000000, 162000000, 158000000,
           170000000, 175000000, 180000000]

# 2. Tính toán và in kết quả
print("Tổng số tháng theo dõi:", len(tai_san))

print("Giá trị tài sản trung bình:",
      sum(tai_san) / len(tai_san))

gia_tri_cao_nhat = max(tai_san)
thang_cao_nhat = tai_san.index(gia_tri_cao_nhat) + 1

print("Tháng có tài sản cao nhất:", thang_cao_nhat)
print("Giá trị cao nhất:", gia_tri_cao_nhat)

tang_truong = tai_san[-1] - tai_san[0]
print("Mức tăng trưởng từ tháng 1 đến tháng 6:", tang_truong)