class Human:
    # hàm khởi tạo
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def display_info(self):
        print("\n===== HUMAN INFO =====")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        print("======================\n")

    def sing(self, song):
        print(f"{self.name} is singing: {song}")

# 4 tính chất của OOP:
    # 1. Đóng gói (Encapsulation): che giấu dữ liệu (password, ...)
    # 2. Kế thừa (Inheritance): dùng lại thuộc tính & phương thức của lớp cha
    # 3. Đa hình (Polymorphism): cùng 1 tên hàm, thực hiện hành động khác nhau
    # 4. Trừu tượng (Abstraction): ghi tên phương thức trước, viết nội dung hành động sau