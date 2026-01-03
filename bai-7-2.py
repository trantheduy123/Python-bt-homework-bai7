'''
Docstring for bai-7-2

Hãy tạo một lớp BankAccount để quản lý tài khoản ngân hàng với:

'''

class BankAccount: 
    def __init__(self,name,age, student_id):
        self.name = name
        self.age = age
        self.student_id = student_id
        self._balance = 0 # so du ban dau
        pass

    # nap tien
    def deposit(self,amount):
        if amount > 0:
            self._balance += amount
            print(f'nap {amount:,} tien vao tai khoan thanh cong')
        else:
            print('so tien phai nap la so duong')
    # rut tien
    def withdraw(self,amount):
        if amount <= 0:
            print(' so tien phai rut la so duong')
        elif amount > self._balance:
            print('so du khong du de rut tien')
        else:
            self._balance -= amount
            print(f'Rut {amount:,} thanh cong')
    
    # lay so du
    def get_balance(self):
        return self._balance
    
    # hien thi thong tin 
    def display_infor(self):
        print('ten : ',self.name)
        print('tuoi : ',self.age)
        print('ma so: ',self.student_id)
        print(f'so du tai khoan : {self._balance}')
    

    # chuong trinh chinh 
name = input('nhap ten : ')
age = int(input('nhap tuoi: '))
student_id = input('nhap ma so: ')

acount = BankAccount(name,age, student_id)
nap = int(input('nhap so tien vao tai khoan: '))
acount.deposit(nap)
print(f'so du tai khoan :{acount.get_balance():,}')

rut=int(input('nhap so tien rut tu tai khoan: '))
acount.withdraw(rut)
print(f'so du tai khoan :{acount.get_balance():,}')

class Taikhoan_Nganhang ():
    def __init__(self,tenhocsinh,tuoi,maso):
        self.tenhocsinh = tenhocsinh
        self.tuoi = tuoi
        self.maso = maso
        self._sodu = 0
        pass
    def naptien(self,soluong):
        if soluong > 0:
            self._sodu += soluong
            print(f'Nạp {soluong:,} vào tài khoản thành công.')
        else:
             print('Số tiền nạp phải là số dương.')
    def rutien(self,soluong):
        if soluong <=0 :
            print('Số tiền rút phải là số dương.')
        elif soluong > self._sodu:
              print('Số dư không đủ để rút.')
        else:
            self._sodu -= soluong
            print(f'Rút {soluong:,} thành công.')
    def get_sodu(self):
        return self._sodu

    def hienthi_info(self):
        print('Tên:', self.tenhocsinh)
        print('Tuổi:', self.tuoi)
        print('Mã số:', self.maso)
        print(f'Số dư tài khoản: {self._sodu:,}')

tenhocsinh = input('Nhập tên: ')
tuoi = int(input('Nhập tuổi: '))
maso = input('Nhập mã số: ')

taikhoan = Taikhoan_Nganhang(tenhocsinh,tuoi,maso)

nap = int(input('Nhập số tiền nạp vào tài khoản: '))
taikhoan.naptien(nap)
print('>>> Số dư tài khoản:', f"{taikhoan.get_sodu():,}")

rut = int(input('Nhập số tiền rút từ tài khoản: '))
taikhoan.rutien(rut)
print('>>> Số dư tài khoản:', f"{taikhoan.get_sodu():,}")