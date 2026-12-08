# Khai báo đối tượng tổng quát
class Animal:
    # Hàm khởi tạo
    def __init__(self, name, species, age, color):
        self.name = name
        self.species = species
        self.age = age
        self.color = color

    # Phương thức hiển thị thông tin
    def display_info(self):
        print(f"====== Animal Information ======")
        print(f"Name: {self.name}")
        print(f"Species: {self.species}")
        print(f"Age: {self.age}")
        print(f"Color: {self.color}")
        print(f"=================================")

    # Phương thức ăn
    def eat(self, food):
        print(f"{self.name} is eating {food}.")