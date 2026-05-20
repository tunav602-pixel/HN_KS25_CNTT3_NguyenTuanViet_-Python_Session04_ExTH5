is_active = True
bill_special = 0    
customer = 0        
total_revenue = 0   

while is_active:
    try:
        bill_input = input(f"Khách hàng {customer + 1} - Nhập giá trị hóa đơn: ")
        bill = int(bill_input)
        
        if bill < 0:
            print("Hóa đơn không thể âm! Vui lòng nhập lại.")
            continue
            
    except ValueError:
        print("Vui lòng nhập đúng kiểu dữ liệu (số nguyên)!")
        continue

    # Quy tắc 2: 
    customer += 1           
    total_revenue += bill       
    if bill >= 1000000:
        bill_special += 1       

    while True:
        is_continue = input("Có muốn nhập tiếp không? (C/K): ").strip().upper()
        
        if is_continue in ["C", "K"]:
            break 
        else:
            print("Vui lòng chỉ nhập 'C' (Có) hoặc 'K' (Không)!")

    if is_continue == "K":
        is_active = False

#  Quy tắc 3 & 4
print("\n---- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ----")
print(f"Tổng số hóa đơn đã xử lý: {customer} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue:,} VNĐ.")
print(f"Số hóa đơn lớn (>= 1,000,000 VNĐ): {bill_special} hóa đơn.")

# Xử lý Quy tắc 4
if customer > 0:
    percentage = (bill_special / customer) * 100
    print(f"Tỷ lệ hóa đơn lớn đạt: {percentage:.1f}% trên tổng số đơn hàng.")
else:
    print("Tỷ lệ hóa đơn lớn đạt: 0.0% (Chưa có hóa đơn nào được nhập).")
    