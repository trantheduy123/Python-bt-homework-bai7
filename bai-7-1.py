'''
Docstring for bai-7-1
Yêu cầu: Hãy tạo một lớp Student để quản lý thông tin học sinh với các thuộc tính và phương
thức sau:
Ο Thuộc tính:
name (tên học sinh)
age (tuổi)
student_id (mã số học sinh)
o Phương thức:
display_info()
Thuật giải:
* Nhập:
Tên
Tuổi
Mã số học sinh
Xuất:
Thông tin của học sinh
'''

class Student:
    #ham khoi tao
    def __init__(self,name,age,student_id):
        self.name = name 
        self.age = age
        self.student_id =   student_id

    # method
    def display_info(self):
        print('Ten hoc sinh:', self.name)
        print('Tuoi: ',self.age)
        print('ma so hoc sinh:',self.student_id)


# chuong trinh 
name = input('nhap ten hoc sinh: ')
age =int(input('Nhap tuoi: '))
student_id = input('nhap ma so hoc sinh: ')

hocsinh = Student(name,age,student_id)
hocsinh.display_info()

class Student:
    def __init__(self,tenhocsinh,tuoi,maso):
        self.tenhocsinh = tenhocsinh
        self.tuoi = tuoi
        self.maso = maso
        pass

    def hienthiinfo(self):
        print('Họ tên học sinh: ', self.tenhocsinh)
        print('Tuổi: ', self.tuoi)
        print('Mã số: ', self.maso)

# chuong trinh main
tenhocsinh = input('nhap ten hoc sinh: ')
tuoi = int(input('Nhap tuoi: '))
maso = int(input('Nhap ma so hoc sinh'))

hs = Student(tenhocsinh,tuoi,maso)
hs.hienthiinfo()