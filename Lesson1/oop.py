# OOP - Object Oriented Programming - Lập trình hướng đối tượng

# Khái niệm: là cách mô tả thế giới thực vào chương trình máy tính

# Đối tượng tổng quát: class
# Đối tượng cụ thể: object

# Ví dụ: mô tả Human (con người)
    # atributes (thuộc tính): đặc điểm của đối tượng (name, age, gender, ...)
    # methods (phương thức): hành động của đối tượng (eat, sleep, work, ...)

# Khai báo lớp đối tượng (đối tượng tổng quát)
class Human:
    # Hàm khởi tạo (constructor) - phương thức có sẵn
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    # Hàm hiển thị thông tin
    def __str__(self):
        return f'{self.name} - {self.age} - {self.gender}'

    def display_info(self):
        print(f'===== HUMAN INFO =====')
        print(f'Name: {self.name}')
        print(f'Age: {self.age}')
        print(f'Gender: {self.gender}')
        print(f'=======================')

    def sing(self, song:str):
        print(f'{self.name} is singing {song}')

# Khai báo đối tượng cụ thể (object)
human1 = Human('Việt Cường', 12, 'male')
human2 = Human('Lê Khương', 13, 'male')

# Hiển thị thông tin
print(human1)
print('Tên của human1:', human1.name)
print('Tên của human2:', human2.name)

# Sử dụng phương thức
human1.display_info()
human2.display_info()

# Phương thức hát
human1.sing('No flaws')
human2.sing('Gì cũng được')