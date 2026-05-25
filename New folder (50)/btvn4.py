print("   HỆ THỐNG CHUẨN HÓA DỮ LIỆU ĐĂNG KÝ HỌC VIÊN   ")
print("--------------RIKKEI EDUCATION--------------------")
raw_n = input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip()

if not raw_n.isdigit() or int(raw_n) <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    print("Chương trình kết thúc.")
else:
    n = int(raw_n)
    
    for i in range(1, n + 1):
        print(f"\n[Phiếu số {i}]")
        raw_ticket = input("Nhập chuỗi dữ liệu thô: ")
        
        parts = raw_ticket.split('|')
        
        if len(parts) < 4:
            print("=> Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
            
        
        name = parts[0].strip().title()          
        course_name = parts[1].strip().title()   
        student_code = parts[2].strip().upper()  
        email = parts[3].strip().lower()        
        
        if email.find("@") == -1:
            print("=> Email không hợp lệ. Bỏ qua phiếu này")
            continue
            
        if len(student_code) < 5:
            print("=> Mã học viên quá ngắn. Bỏ qua phiếu này")
            continue
            
        course_code_part = course_name.upper().replace(" ", "-")
        confirmation_code = f"{student_code}_{course_code_part}"
        
      
        print("\n---- PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA ----")
        print(f"Học viên:    {name}")
        print(f"Khóa học:    {course_name}")
        print(f"Mã học viên: {student_code}")
        print(f"Email:       {email}")
        print(f"Mã xác nhận: {confirmation_code}")
       