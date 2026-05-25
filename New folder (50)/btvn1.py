student_name = " nguYEn vAn a "
student_code = " rk-001-python "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ và tên: ", student_name)
print("Mã học viên: ", student_code)
print("Email: ", email) 

# lỗi sai ở đây là do việc chỉ sử dụng các hàm để check mà quên mất rằng không gán biến mới nên mới ko thể in ra được 
