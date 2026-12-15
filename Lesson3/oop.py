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

# Lớp Student kế thừa từ lớp Human
class Student(Human):
    def __init__(self, name, age, gender, school):
        # Gọi hàm khởi tạo từ lớp cha (Human)
        super().__init__(name, age, gender)
        # Thuộc tính riêng của lớp Student
        self.school = school

    # Tính chất đa hình
    def display_info(self):
        print("\n===== STUDENT INFO =====")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        print(f"School: {self.school}")
        print("======================\n")

    # Phương thức sửa thông tin trường học (school)
    def change_school(self, new_school:str):
        if new_school.strip() == '':
            print('Tên trường không được để trống!')
        else:
            # Cập nhật thông tin trường học 
            self.school = new_school
            print(f'Đã cập nhật trường học thành {new_school}')
            # Hiển thị thông tin mới của Student
            self.display_info()

    # Phương thức sửa thông tin tuổi (age)
    def change_age(self):
        try:
            # Nhập dữ liệu tuổi mới (số nguyên dương)
            new_age = int(input('Nhập tuổi mới: '))
            if new_age < 0:
                print('Tuổi phải là số nguyên dương!')
            else:
                # Cập nhật thông tin tuổi
                self.age = new_age
                print(f'Đã cập nhật tuổi thành {new_age}')
                # Hiển thị thông tin mới của Student
                self.display_info()
        except:
            print('Tuổi phải là số nguyên dương!')

# ============== LUYỆN TẬP ==============
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def display_info(self):
        print("\n===== ANIMAL INFO =====")
        print(f"Name (tên): {self.name}")
        print(f"Species (loài): {self.species}")
        print("======================\n")

    def eat(self, food):
        print(f"{self.name} is eating {food}")


class Dog(Animal):
    def __init__(self, name, species, breed):
        # Kế thừa thuộc tính từ lớp cha Animal
        super().__init__(name, species)
        # Thêm thuộc tính riêng của lớp Dog
        self.breed = breed

    # Ghi đè phương thức display_info từ lớp cha Animal
    def display_info(self):
        print("\n===== DOG INFO =====")
        print(f"Name (tên): {self.name}")
        print(f"Species (loài): {self.species}")
        print(f"Breed (giống): {self.breed}")
        print("======================\n")

    # Phương thức mới cho lớp Dog
    def bark(self):
        print(f"{self.name} is barking: Woof! Woof!")