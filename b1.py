# Bước 1: Khai báo ma trận 3x3 chứa doanh thu (3 chi nhánh, mỗi chi nhánh 3 tháng)
# Điền sẵn số 0 để bạn dễ hình dung cấu trúc dòng và cột
doanh_thu = [
    [0, 0, 0],  # Chi nhánh 1 (Tháng 1, Tháng 2, Tháng 3)
    [0, 0, 0],  # Chi nhánh 2 (Tháng 1, Tháng 2, Tháng 3)
    [0, 0, 0]   # Chi nhánh 3 (Tháng 1, Tháng 2, Tháng 3)
]

# Bước 2: Nhập dữ liệu bằng vòng lặp lồng nhau
# Vòng lặp ngoài: Duyệt qua từng chi nhánh (chỉ số index chạy từ 0 đến 2)
for i in range(3):
    chi_nhanh_hien_tai = i + 1
    print("--- Nhập dữ liệu cho Chi nhánh " + str(chi_nhanh_hien_tai) + " ---")
    
    # Vòng lặp trong: Duyệt qua từng tháng của chi nhánh đó (chỉ số index chạy từ 0 đến 2)
    for j in range(3):
        thang_hien_tai = j + 1
        
        # Tạo câu hỏi nhập liệu tường minh
        cau_hoi = "Nhập doanh thu Chi nhánh " + str(chi_nhanh_hien_tai) + ", tháng " + str(thang_hien_tai) + ": "
        
        # Nhập dữ liệu và chuyển thành số nguyên
        so_tien = int(input(cau_hoi))
        
        # Lưu số tiền vào đúng vị trí dòng i, cột j trong ma trận
        doanh_thu[i][j] = so_tien
        
    print()  # Tạo một dòng trống cho dễ nhìn

# Bước 3: Hiển thị báo cáo ra màn hình
print("-------------- Kết quả --------------")

# Vòng lặp ngoài duyệt chi nhánh trước
for i in range(3):
    chi_nhanh_hien_tai = i + 1
    
    # Vòng lặp trong duyệt tháng sau để gom dữ liệu theo chi nhánh
    for j in range(3):
        thang_hien_tai = j + 1
        so_tien_da_luu = doanh_thu[i][j]
        
        # In kết quả dạng chuỗi nối bằng dấu cộng truyền thống
        print("Chi nhánh " + str(chi_nhanh_hien_tai) + ", tháng " + str(thang_hien_tai) + ": " + str(so_tien_da_luu) + " triệu đồng")
