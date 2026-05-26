# (1) Phân tích lỗi
# Dò luồng thực thi của chương trình (trace code).
# Luồng thực thi của chương trình hiện tại:
# Bước 1: Sẽ khởi tạo vòng lặp for với biến nhân viên và range lặp 3 lần
# Bước 2: Khởi tạo tổng ngân sách cần chi qua biến budget 
# Bước 3: Nhập mức lương của nhân viên
# Bước 4: Cộng dồn mức lương đó vào trong budget 
# Bước 5: Lặp lại cho các vòng lặp tiếng theo

# Giải thích rõ tại sao biến total_budget không cộng dồn được mà chỉ giữ lại giá trị của lần nhập cuối cùng.
# Lý do total_budget không cộng dồn được là vì sau mỗi lần lặp nó sẽ khởi tạo lại và gán giá trị = 0 nên chỉ giữ lại được giá trị cuối cùng

# Chỉ ra lỗi logic kinh điển liên quan đến vòng lặp và gán giá trị.
# Lỗi kinh điển: là khởi tạo biến cộng dồn ngay trong vòng lặp vì thế nó sẽ bị thay đổi sau mỗi vòng lặp

# (2) Sửa lỗi
# Viết lại source code đúng chuẩn.
# Đảm bảo hệ thống tính đúng tổng quỹ lương khi nhập nhiều nhân viên.
# Code nên sạch sẽ, dễ đọc và có comment giải thích.
print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# Khởi tạo chiếc hộp đựng tổng tiền
total_budget = 0
# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1,4):
    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input("Nhập mức lương (VNĐ): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong 3 người in tổng tiền ra màn hình
print("=> KẾT QUẢ: TỔNG TIỀN NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")
