raw_data = "  eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    # Hiển thị menu hệ thống
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    match choice:
        case "1":
            print("\n--- DỮ LIỆU GỐC ---")
            print(raw_data)
            
        case "2":
            print("\n--- CHUẨN HÓA DỮ LIỆU VÀ IN BÁO CÁO ---")
            raw_employees = raw_data.strip().split('|')
            
            for emp_str in raw_employees:
                parts = emp_str.split(';')
                if len(parts) < 4:
                    continue
                
                emp_id = parts[0].strip().upper()
                name = parts[1].strip().title()
                dept = parts[3].strip().upper()
                
                
                phone_raw = parts[2].strip().replace("-", "")
                if phone_raw.isdigit():
                    masked_phone = "******" + phone_raw[6:]
                else:
                    masked_phone = "Invalid Format"
                
                print(f"{emp_id:<10}{name:<20}{masked_phone:<16}{dept:<12}")
                
        case "3":
            print("\n--- TÌM KIẾM NHÂN VIÊN ---")
            search_id = input("Nhập mã ID nhân viên cần tìm: ").strip().upper()
            
            found = False
            
            raw_employees = raw_data.strip().split('|')
            
            for emp_str in raw_employees:
                parts = emp_str.split(';')
                if len(parts) < 4:
                    continue
                
                current_id = parts[0].strip().upper()
                
                if current_id == search_id:
                    
                    name = parts[1].strip().title()
                    dept = parts[3].strip().upper()
                    
                    phone_raw = parts[2].strip().replace("-", "")
                    if phone_raw.isdigit():
                        masked_phone = "******" + phone_raw[6:]
                    else:
                        masked_phone = "Invalid Format"
                    
                    print("\n[Kết quả tìm thấy]")
                    print(f"Mã ID:       {current_id}")
                    print(f"Họ tên:      {name}")
                    print(f"Số ĐT:       {masked_phone}")
                    print(f"Phòng ban:   {dept}")
                    
                    found = True
                    break  
            
            if not found:
                print("Không tìm thấy nhân viên")
                
        case "4":
            print("Thoát chương trình")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!") 