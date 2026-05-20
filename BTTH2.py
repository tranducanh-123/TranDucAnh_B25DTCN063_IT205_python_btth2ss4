total_revenue = 0 
count = 0
for i in range(1,8) :
    revenue = float(input(f"Nhập doanh thu Ngày {i}: "))
    total_revenue += revenue
    if revenue >= 5000000 : 
        count += 1
    
print("---BÁO CÁO DOANH THU TUẦN RIKKEI STORE---")
print(f"Tổng doanh thu cả tuần : {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày : {total_revenue/7 } VND ")
print(f"Số ngày đạt foanh thu mục tiêu >= 5000000: {count} ngày")