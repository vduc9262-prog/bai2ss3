print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")
    
    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    # Kiểm tra điều kiện
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
        bonus_amount = working_days * 200000
        print("→ Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VND tiền thưởng!")
        print("---------------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")


# thiếu else thiếu điều kiện còn lại nên khi = 0 nó dính luôn cả điều kiện với nhau dẫn đến 
# bằng 0 vẫn dính điều kiện dưới 