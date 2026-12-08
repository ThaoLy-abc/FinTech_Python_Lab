# Bài 2: Trích xuất Dữ liệu Chuỗi Thời gian bằng Slicing

# Khai báo danh sách giá cổ phiếu
vic_prices = [42000, 42500, 41800, 43000, 43500,
              44000, 43800, 44500, 45000, 46000]

# 1. Lấy giá 4 phiên đầu tiên
phien_dau = vic_prices[:4]
print("4 phiên đầu tiên:", phien_dau)

# 2. Lấy giá 4 phiên gần nhất
phien_cuoi = vic_prices[-4:]
print("4 phiên gần nhất:", phien_cuoi)

# 3. Lấy dữ liệu tại các vị trí chẵn
phien_chan = vic_prices[::2]
print("Các phiên ở vị trí chẵn:", phien_chan)

# 4. Tính giá trung bình
trung_binh_4 = sum(phien_cuoi) / len(phien_cuoi)
trung_binh_10 = sum(vic_prices) / len(vic_prices)

print("Giá trung bình 4 phiên gần nhất:", trung_binh_4)
print("Giá trung bình 10 phiên:", trung_binh_10)

if trung_binh_4 > trung_binh_10:
    print("Giá trung bình 4 phiên gần nhất lớn hơn.")
elif trung_binh_4 < trung_binh_10:
    print("Giá trung bình 4 phiên gần nhất nhỏ hơn.")
else:
    print("Hai giá trị trung bình bằng nhau.")