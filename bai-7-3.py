'''
Docstring for bai-7-3
Yêu cầu: Hãy xây dựng một hệ thống quản lý nhân sự trong công ty với các lớp sau:
o Lớp Person (Lớp cha)
Thuộc tính:
name (tên)
age (tuổi)
introduce(): Hiển thị thông tin cá nhân.
Phương thức:
o Lớp Employee (Kế thừa từ Person)
Bài tập Python cơ bản Tháng 10/2023 Trang 26
TIT TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN
TRUNG TÂM TIN HỌC
T
Thuộc tính:
employee_id (mã nhân viên)
position (chức vụ)
salary (lương)
Phương thức:
display_info(): Hiển thị thông tin nhân viên.
Lớp Manager (Kế thừa từ Employee)
Thuật giải:
Thuộc tính bổ sung:
bonus (tiền thưởng)
Phương thức:
Ghi đè display_info(): Hiển thị thông tin 
'''

class Person:
    def __init__(self,name, age):
        self.name = name
        self.age = age
        pass
    def introduce(self):
        print(f'ten: {self.name}')
        print(f'tuoi: {self.age}')
    # LỚP EMPLOYEE (KẾ THỪA PERSON)

class Employee(Person):
    def __init__(self, name, age,employee_id,position,salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.position = position
        self.salary = salary
    
    def display_info(self):
        self.introduce()
        print(f'ma nhan vien {self.employee_id}')
        print(f'chuc vu {self.position}')
        print(f'luong: {self.salary}')

class Manager(Employee):
    def __init__(self, name, age, employee_id, position, salary,bonus):
        super().__init__(name, age, employee_id, position, salary)
        self.bonus = bonus
    
    def display_info(self):
        super().display_info()
        print(f'tien thuong: {self.bonus}')


print("NHẬP THÔNG TIN NHÂN VIÊN")

name = input("Nhập tên: ")
age = int(input("Nhập tuổi: "))
employee_id = input("Nhập mã nhân viên: ")
position = input("Nhập chức vụ: ")
salary = float(input("Nhập lương: "))

employee = Employee(name, age, employee_id, position, salary)

print("\nTHÔNG TIN NHÂN VIÊN:")
employee.display_info()

print("\nNHẬP THÔNG TIN QUẢN LÝ")

name = input("Nhập tên: ")
age = int(input("Nhập tuổi: "))
employee_id = input("Nhập mã quản lý: ")
position = input("Nhập chức vụ: ")
salary = float(input("Nhập lương: "))
bonus = float(input("Nhập tiền thưởng: "))

manager = Manager(name, age, employee_id, position, salary, bonus)

print("\nTHÔNG TIN QUẢN LÝ:")
manager.display_info()