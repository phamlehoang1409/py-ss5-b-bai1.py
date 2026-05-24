# Cách duyệt cũ khiến dữ liệu bị trộn lẫn vì nó ép chương trình phải "đi hỏi"
# toàn bộ các chi nhánh cho cùng một tháng trước khi chuyển sang tháng tiếp theo
# 2
# Vòng lặp ngoài (Outer Loop): Nên duyệt theo Chi nhánh.
# Mục đích: Đảm bảo chương trình tập trung giải quyết xong toàn bộ dữ liệu của chi nhánh thứ nhất, sau đó mới di chuyển sang chi nhánh thứ hai. Đây chính là "đơn vị chứa"  chính của dữ liệu
# Vòng lặp trong (Inner Loop): Nên duyệt theo Tháng
# Mục đích: Trong mỗi chi nhánh đang được xét, chương trình sẽ lần lượt thu thập doanh thu cho các tháng tương ứng
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = float(input("Nhập doanh thu Chi nhánh " + str(branch) + ", tháng " + str(month) + ": "))
        print("Chi nhánh " + str(branch) + ", tháng " + str(month) + ": " + str(revenue) + " triệu đồng")