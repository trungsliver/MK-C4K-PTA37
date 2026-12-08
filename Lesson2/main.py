import oop

# Khởi tạo đối tượng cụ thể (object)
animal_1 = oop.Animal('Cheems', 'Dog (Shiba)', 5, 'Yellow')
animal_2 = oop.Animal('Chill', 'Shark', 2, 'Blue')
animal_3 = oop.Animal('Doraemon', 'Cat', 3, 'Blue')

# Phương thức hiển thị thông tin
animal_1.display_info()
animal_2.display_info()
animal_3.display_info()

# Phương thức ăn
animal_1.eat('pate')
animal_2.eat('giant trevally')
animal_3.eat('dorayaki')

# Bài 2: Tạo lớp Rectangle với các thuộc tính: length, width.  
# Tạo phương thức tính diện tích và chu vi của hình chữ nhật. 
# Test ở file main.py: tạo đối tượng, tính chu vi, diện tích.
rectangle_1 = oop.Rectangle(5, 3)
print(f"Diện tích hình chữ nhật: {rectangle_1.area()}")
print(f"Chu vi hình chữ nhật: {rectangle_1.perimeter()}")

rectangle_2 = oop.Rectangle(10, 4)
print(f"Diện tích hình chữ nhật: {rectangle_2.area()}")
print(f"Chu vi hình chữ nhật: {rectangle_2.perimeter()}")

# Bài 3: Tạo lớp BankAccount với các thuộc tính: 
            # account_number: số tài khoản 
            # owner: tên chủ tài khoản
            # balance: số dư tài khoản
# Tạo phương thức:
            # deposit(amount): nạp tiền vào tài khoản
            # withdraw(amount): rút tiền từ tài khoản
            # display_balance(): hiển thị số dư tài khoản
            # (amount: số tiền nạp/rút theo đơn vị $)

# Khởi tạo bank account
account_1 = oop.BankAccount('999999', 'Duy Khôi', 1000)
while True:
    print(f'\n====== Bank Account Menu ======')
    print(f'1. Hiển thị số dư tài khoản')
    print(f'2. Nạp tiền vào tài khoản')
    print(f'3. Rút tiền từ tài khoản')
    print(f'4. Thoát')
    print(f'================================')
    choice = input("Chọn một tùy chọn (1-4): ")

    if choice == '1':
        account_1.display_balance()
    elif choice == '2':
        try:
            amount = float(input("Nhập số tiền nạp: "))
            account_1.deposit(amount)
        except ValueError:
            print("Vui lòng nhập một số hợp lệ.")
    elif choice == '3':
        try:
            amount = float(input("Nhập số tiền rút: "))
            account_1.withdraw(amount)
        except ValueError:
            print("Vui lòng nhập một số hợp lệ.")
    elif choice == '4':
        print("Thoát khỏi chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")