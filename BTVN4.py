"""
Input:
ticket_count: số lượng phiếu đăng ký cần xử lý
raw_ticket: chuỗi chứa thông tin thô của từng phiếu
Output: Phiếu đăng ký kèm mã xác nhận tự động hoặc thông báo bỏ qua nếu gặp lỗi dữ liệu

Luồng chương trình:
Bước 1: Nhập ticket_count. Nếu <= 0, in thông báo Số lượng phiếu đăng ký không hợp lệ và dừng chương trình.
Bước 2: Dùng vòng lặp for chạy theo số lượng ticket_count.
Bước 3: Nhập chuỗi raw_ticket cho từng phiếu trong vòng lặp.
Bước 4: Dùng .split("|") để tách chuỗi thành danh sách. 
Nếu danh sách không khác 4 phần tử, in thông báo Dữ liệu đăng ký không hợp lệ và dùng continue để chuyển sang phiếu tiếp theo.
Bước 5: Trích xuất các phần tử và xử lí qua
Bước 6: Nếu độ dài student_code sau chuẩn hóa < 5 ký tự, in thông báo lỗi và dùng continue.
Bước 7: Sử dụng toán tử not in để kiểm tra ký tự @ trong email. Nếu không có, in thông báo lỗi và dùng continue.
Bước 8: Nối chuỗi theo công thức: Mã học viên + dấu gạch dưới + Tên khóa học viết hoa liền nhau bằng dấu gạch ngang
Bước 9: In phiếu đăng ký đã chuẩn hóa ra màn hình theo đúng định dạng yêu cầu.
"""

import sys
ticket_count = int(input("Nhập số lượng phiếu đăng ký cần xử lý: "))

if ticket_count <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    sys.exit()

for i in range(1, ticket_count + 1):
    print(f"\n--- Nhập phiếu đăng ký thứ {i} ---")
    raw_ticket = input("Nhập chuỗi đăng ký (Họ tên | Khóa học | Mã | Email): ")
    
    parts = raw_ticket.split("|")
    if len(parts) != 4:
        print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
        continue
        
    student_name = parts[0].strip().title()
    course_name = parts[1].strip().title()
    student_code = parts[2].strip().upper()
    email = parts[3].strip().lower()
    
    if len(student_code) < 5:
        print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
        continue
        
    if "@" not in email:
        print("Email không hợp lệ. Bỏ qua phiếu này")
        continue
        
    course_code_format = course_name.upper().replace(" ", "-")
    confirmation_code = f"{student_code}_{course_code_format}"
    
    print(
        f"\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====\n"
        f"Học viên: {student_name}\n"
        f"Khóa học: {course_name}\n"
        f"Mã học viên: {student_code}\n"
        f"Email: {email}\n"
        f"Mã xác nhận: {confirmation_code}\n"
    )