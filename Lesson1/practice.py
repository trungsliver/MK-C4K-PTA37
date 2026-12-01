# Variables - Biến số
    # Khái niệm: dùng để lưu trữ dữ liệu
    # Đặc điểm: có thể thay đổi khi lâp trình
name = 'Duc Trung'
a, b, c = 1, 2, 3
    # Quy tắc đặt tên biến: 
        # chỉ gồm chữ cái tiếng anh, số, dấu gạch dưới
        # không được bắt đầu bằng số
        # không được trùng với từ khóa của Python
        # phân biệt chữ hoa và chữ thường
    # 2 kiểu đặt tên: camelCase và snake_case
myFullName = 'Chu An Bình'
my_full_name = 'Đặng Thanh Phong'

# Data types - Kiểu dữ liệu
    # string: chuỗi / xâu ký tự
city = 'Hà Nội'
    # int (integer): số nguyên
age = 2
    # float: số thực
score = 9.5
    # boolean: logic, chỉ gồm 2 giá trị True/False - ĐÚng/Sai
is_student = True

# Các cách hiển thị dữ liệu
    # Cách 1: dùng dấu +
print('Name: ' + name)
    # Cách 2: dùng dấu ,
print('Age:', age)
    # Cách 3: dùng f-string
print(f'tôi tên là {name}, sống tại {city}, điểm trung bình là {score}')
    # Cách 4: dùng format
print(f'''
Cường đang nghe nhạc
Khương đang chơi Roblox''')
    # Lưu ý:
        # \n: xuống dòng
        # \t: tab (1 tab = 4 khoảng trắng)
        # end='': ký tự kết thúc của print

# Input - Nhập dữ liệu
    # Mặc định khi nhập, data type = string
    # Để chuyển sang kiểu dữ liệu khác, dùng hàm int(), float(), bool()
    # Hàm kiểm tra kiểu dữ liệu: type()

# Operators - Toán tử
    # Toán tử số học: +, -, *, /, //, %, **
    # Toán tử so sánh: ==, !=, >, <, >=, <=
    # Toán tử logic: and, or, not

# Câu điều kiện - Conditions statements
    # Dạng thiếu: if ...
    # Dạng đủ: if ... else ...
    # Dạng đa nhánh: if ... elif ... else ...
    # xử lý lỗi: try ... except ...

# Vòng lặp - Loops
    #  Vòng lặp for - Vòng lặp hữu hạn (biết trước số lần lặp)
        # range(start, stop, step): chạy từ start đến stop-1, bước nhảy step
    # Vòng lặp while - Vòng lặp vô hạn (không biết trước số lần lặp)
        # while <điều kiện>: chạy đến khi điều kiện sai
    # câu lệnh điều khiển:
        # break: thoát vòng lặp, bỏ qua toàn bộ cac lần lặp còn lại
        # continue: bỏ qua lần lặp hiện tại, tiếp tục lần lặp tiếp theo

# Arrays - Mảng, danh sách
    # Create: [] [1, 2.5, 'Khôi', True]
    # Read:
        # len(): trả về độ dài / số lượng phần tử
        # truy cập phần tử: array[index] (index bắt đầu từ 0)
        # 3 cách duyệt mảng: dùng cả index và value, chỉ dùng value, dùng hàm có sẵn enumerate()
    # Update:
        # Thêm phần tử vào cuối danh sách: append()
        # Thêm phần tử vào vị trí bất kỳ: insert(index, value)
        # Thay đổi giá trị phần tử: array[index] = new_value
    # Delete:
        # Xóa phần tử theo index: array.pop(index)
        # Xóa phần tử theo value: array.remove(value)
        # Xóa tất cả phần tử: array.clear()
    # Sắp xếp: 
        # sort(): thứ tự tăng dần
        # sort(reverse=True): thứ tự giảm dần
    # Khác: min(), max()

# String methods - Các phương thức của chuỗi
    # len(): độ dài chuỗi
    # sub string: xâu con
    # strip(): xóa khoảng trắng ở đầu và cuối str
    # split(): tách chuỗi
    # join(): gộp chuỗi
    # replace(): thay thế
    # chuẩn hóa: upper(), lower(), title()

# Hàm / chương trình con - Function
    # Tham số đầu vào: parameters
    # Giá trị trả về: return