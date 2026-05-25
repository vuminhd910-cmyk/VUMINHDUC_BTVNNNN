transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip() 

raw_transaction = transaction.split('|') 

student_name = raw_transaction[0].strip().title()
course_code = raw_transaction[1].strip().upper()
amount_price = int(raw_transaction[2].strip()) 
status = raw_transaction[3].strip().upper()


print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"số tiền: {amount_price}")
print(f"Trạng thái: {status}")


# lỗi sai ở đây đầu tiên là do sử dụng dấu phân cách sai khi sử dụng hàm split(), khiến chúng ta không thể tách chuỗi ra được 
# thứ 2 là đã quen gán lại giá trị mới khi sử dụng hàm strip() 