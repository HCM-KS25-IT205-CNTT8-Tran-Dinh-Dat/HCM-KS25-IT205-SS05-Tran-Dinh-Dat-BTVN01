branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

result = ""

# Đảo vòng lặp chi nhánh ra ngoài để gom dữ liệu theo từng chi nhánh
for branch in range(1, branch_count + 1):
    # Vòng lặp tháng ở trong để chạy đủ 3 tháng của chi nhánh đó trước
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        
        # Nối chuỗi kết quả theo đúng thứ tự
        result = result + f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"

print("-------------- Kết quả --------------")
print(result)