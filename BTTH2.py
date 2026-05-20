total_revenue = 0
target_days_count = 0

for day in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {day}: "))
    total_revenue += revenue
    if revenue >= 5000000:
        target_days_count += 1

average_revenue = total_revenue / 7

print("\n--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {int(average_revenue)} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {target_days_count} ngày")