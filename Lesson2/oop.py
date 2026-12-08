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

# Bài 2:
class Rectangle:
    # Hàm khởi tạo
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Phương thức tính diện tích
    def area(self):
        return self.length * self.width

    # Phương thức tính chu vi
    def perimeter(self):
        return 2 * (self.length + self.width)

# Bài 3:
class BankAccount:
    # Hàm khởi tạo
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    # Hiển thị thông tin tài khoản
    def display_balance(self):
        print(f"\n====== Bank Account Information ======")
        print(f"Account Number: {self.account_number}")
        print(f"Owner: {self.owner}")
        print(f"Balance: ${self.balance:.2f}")
        print(f"======================================")

    # Phương thức nạp tiền
    def deposit(self, amount):
        # Số tiền nạp phải là số dương
        if amount > 0:
            self.balance += amount
            print(f"{self.owner} đã nạp ${amount:.2f}")
            print(f"Số dư hiện tại: ${self.balance:.2f}")
        else:
            print("Số tiền nạp phải là số dương.")

    # Phương thức rút tiền
    def withdraw(self, amount):
        # Số tiền rút phải là số dương và không vượt quá số dư
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"{self.owner} đã rút ${amount:.2f}")
                print(f"Số dư hiện tại: ${self.balance:.2f}")
            else:
                print("Số dư không đủ để thực hiện giao dịch.")
        else:
            print("Số tiền rút phải là số dương.")