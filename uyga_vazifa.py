# 1 masala
# class Employes:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
    
#     def get_task(self) -> str:
#         pass

#     def calculate_salary(self) -> float:
#         pass

# class Worker(Employes):
#     def get_task(self) -> str:
#         return "Umumiy ishlab chiqarish ishlarini bajaradi"
    
#     def calculate_salary(self) -> float:
#         return self.salary
    
# class Programmer(Employes):
#     def get_task(self) -> str:
#         return "Kod yozadi va dastur yaratadi"
    
#     def calculate_salary(self) -> float:
#         return self.salary + self.salary * 20 // 100
    

# class Accountant(Employes):
#     def get_task(self) -> str:
#         return "Hisob-kitob va moliyani yuritad"
    
#     def calculate_salary(self) -> float:
#         return self.salary + self.salary * 15 // 100
    

# Klassdan foydalanish

# ishchi = Worker("Ali", 3_000_000)
# print(ishchi.get_task())
# # Umumiy ishlab chiqarish ishlarini bajaradi

# print(ishchi.calculate_salary())
# # 3000000

# dasturchi = Programmer("Bekzod", 10_000_000)
# print(dasturchi.get_task())
# # Kod yozadi va dastur yaratadi

# print(dasturchi.calculate_salary())
# # 12000000

# buxgalter = Accountant("Malika", 8_000_000)
# print(buxgalter.get_task())
# # Hisob-kitob va moliyani yuritadi

# print(buxgalter.calculate_salary())
# # 9200000


# 2 masala
# class Transport:
#     def __init__(self, distance: float) -> None:
#         self.distance = distance
    
#     def calculate_cost(self) -> float:
#         pass

# class Walker(Transport):
#     def calculate_cost(self):
#         return 0

# class Bicycle(Transport):
#     def calculate_cost(self):
#         return self.distance * 200

# class Car(Transport):
#     def calculate_cost(self):
#         return self.distance * 1500 + 10000

# class Train(Transport):
#     def calculate_cost(self):
#         return self.distance * 500

# class Airplane(Transport):
#     def calculate_cost(self):
#         return self.distance * 5000 + 50000


# # Klassdan foydalanish

# piyoda = Walker(10)
# print(piyoda.calculate_cost())
# # 0

# velo = Bicycle(10)
# print(velo.calculate_cost())
# # 2000

# car = Car(10)
# print(car.calculate_cost())
# # 15000 + 10000 = 25000

# train = Train(10)
# print(train.calculate_cost())
# # 5000

# plane = Airplane(10)
# print(plane.calculate_cost())
# # 50000 + 50000 = 100000



# 3 masala
# class Library:
#     def __init__(self, books: list) -> None:
#         self.books = books
    
#     def add_book(self, book_name: str) -> None:
#         self.books.append(book_name)
    
#     def __len__(self):
#         return len(self.books)

#     def __str__(self) -> str:
#         return f"Kutubxonada {self.__len__()} ta kitob mavjud"

# # Klassdan foydalanish

# lib = Library(["Python Asoslari", "Sun'iy Intellekt"])
# print(len(lib))
# # 2

# lib.add_book("Ma'lumotlar bazasi")
# print(len(lib))
# # 3

# print(lib)
# # Kutubxonada 3 ta kitob mavjud.



# 4 masala
# class Payment:
#     def __init__(self, amount: float) -> None:
#         self.amount = amount
    
#     def __str__(self) -> str:
#         return f"To'lov: {self.amount}"

#     def __add__(self, other):
#         return Payment(self.amount + other.amount)
    
#     def __ge__(self, other):
#         return self.amount >= other.amount
    
#     def __le__(self, other):
#         return self.amount <= other.amount
    

# # Klassdan foydalanish

# p1 = Payment(1200)
# p2 = Payment(800)

# p3 = p1 + p2
# print(p3)
# # To'lov: 2000

# print(p1 >= p2)
# # True

# print(p2 <= p1)
# # True



# 5 masala
# class Text:
#     def __init__(self, content: str) -> None:
#         self.content = content
    
#     def __str__(self):
#         return self.content
    
#     def __len__(self):
#         return len(self.content)
    
#     def __add__(self, other):
#         return Text(self.content + other.content)

#     def __eq__(self, value):
#         return self.content == value.content

# # Klassdan foydalanish

# t1 = Text("Hello")
# t2 = Text(" World")

# t3 = t1 + t2
# print(t3)
# # Hello World

# print(len(t3))
# # 11

# print(t1 == t2)
# # False