'''
Docstring for bai-7-4
Xây dựng một hệ thống đặt vé phim sử dụng OOP:
o Lớp Movie
Thuộc tính:
title (tên phim)
duration (thời lượng)
Phương thức:
display_info(): Hiển thị tên phim và thời lượng.
Ο Lớp Cinema
Thuộc tính:
movies (danh sách phim đang chiếu)
Phương thức:
Bài tập Python cơ bản – Tháng 10/2023
T
Trang 27
TIT TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN
TRUNG TÂM TIN HỌC
T
Ο Lớp Ticket
Thuật giải:
add_movie(movie): Thêm phim vào danh sách.
show_movies(): Hiển thị danh sách phim.
Thuộc tính:
movie (tên phim)
price (giá vé)
'''

class Movie:
    def __init__(self,title,duration):
        self.title = title
        self.duration = duration

    def display_info(self):
        print(f'Ten phim: {self.title} | Thoi luong {self.duration} phut')

class Cinema:
    def __init__(self):
        self.movies = []
    
    def add_movie(self,movie):
        self.movies.append(movie)
    
    def show_movies(self):
        if len(self.movies) == '0':
            print('Hien chua co phim nao')
        else:
            print('DANH SACH PHIM DANG CHIEU: ')
            for i, movie in enumerate(self.movies,start=1):
                print(f'{i}. ', end=" ")
                movie.display_info()

class Ticket:
    def __init__(self,movie,price):
        self.movie = movie
        self.price = price
        pass

    def print_ticket(self):
        print("\n===== VÉ XEM PHIM =====")
        print(f'Phim: {self.movie.title}')
        print(f'Thoi luong: {self.movie.duration}')
        print(f'Gia ve: {self.price}')
        print("======================")

cinema = Cinema()

cinema.add_movie(Movie('Avenger',180))
cinema.add_movie(Movie("Conan", 120))
cinema.add_movie(Movie("Doraemon", 95))
cinema.show_movies()


choice = int(input("Nhap ten phim ban muon mua ve: "))
if 1 <= choice <= len(cinema.movies):
    selected_movie = cinema.movies[choice - 1]
    price = 75000
    ticket = Ticket(selected_movie,price)
    ticket.print_ticket()
else:
    print("STT phim khong hop le")