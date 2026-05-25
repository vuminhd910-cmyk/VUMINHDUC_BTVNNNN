raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    choice = int(input( """
===HỆ THONG XU LY THANH VIEN===
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hoa Ho ten va tinh Tuoi
3. Tạo Ma ID va Email tự động
4. Thoat chưong trinh

Nhập lựa chọn của bạn (1-4):

==============================
""")) 
    match choice:
        case 4:
            print('Thoát chương trình')
            break
        case 1:
            print(f'{raw_input}')
        case 2:
            new_full_name=raw_input.strip().split(';')
            print(f'Họ và tên {new_full_name[0].strip().title()}')
            print(f'Tuổi {2026-int(new_full_name[1].strip())}')
        case 3:
            new_full_name = raw_input.strip().split(';')
            user_name=new_full_name[0].strip().title()
            year_date=new_full_name[1].strip()
            email_user = ( user_name[0] +user_name[7] + user_name[11:]).lower() + "@company.com"
            user_name=user_name.split(' ')
            birth_year=new_full_name[1].strip()

            id=user_name[2]+birth_year[-2:]
            print("\n===== THẺ THÀNH VIÊN =====")
            print(f"Họ tên : {new_full_name[0].title()}")
            print(f"Email  : {email_user}")
            print(f"Mã ID  : {id}")
            print("==========================")

        case _:
            print('Mời bạn nhập lựa chọn khác')
 