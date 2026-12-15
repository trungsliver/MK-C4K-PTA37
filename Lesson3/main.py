import oop

# Khởi tạo object Human
human1 = oop.Human('Hải Đăng', 14, 'male')
# Test phương thức (methods) của Human
human1.display_info()
human1.sing("Happy Birthday")

# Khởi tạo object Student
student1 = oop.Student('Việt Cường', 12, 'male', 'MindX')
# Test phương thức (methods) của Student
    # Tính đa hình (ghi đè phương thức)
student1.display_info()
    # Tính kế thừa (sử dụng phương thức từ lớp cha)
student1.sing("No flaws")
    # Phương thức thay đổi thông tin school
student1.change_school('THCS Ngô Gia Tự')
    # Phương thức thay đổi thông tin tuổi
student1.change_age()   # Test nhập tuổi sai kiểu dữ liệu
student1.change_age()   # Test nhập tuổi là số âm
student1.change_age()   # Test nhập tuổi là số nguyên dương

# Đề bài luyện tập:
# Tạo class Animal gồm các thuộc tính: tên, loài
# Viết 2 phương thức cho class Animal

# Tạo class Dog kế thừa từ class Animal và có thêm thuộc tính: giống
# Viết 1 phương thức kế thừa từ class Animal (có sửa đổi)
# Viết 1 phương thức mới cho class Dog

# Yêu cầu:
# - Tạo class ở file oop.py
# - Viết chương trình test tại file main.py
animal_1 = oop.Animal("Tom", "Cat")
animal_2 = oop.Animal("Jerry", "Mouse")
animal_1.display_info()
animal_2.eat("Cheese")

dog1 = oop.Dog("Labador", "Dog", "Husky")
dog1.display_info()
dog1.bark()