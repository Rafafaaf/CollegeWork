import math

number = float(input("Введите число x (дробную часть через точку): "))
result = math.floor(number) + math.ceil(number)
print(result)

input("Нажмите Enter, чтобы выйти")
