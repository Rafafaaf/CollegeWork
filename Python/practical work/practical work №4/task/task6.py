import math

degrees = float(input("Введите угол в градусах: "))
radians = math.radians(degrees)
result = math.sin(radians) + math.cos(radians) + math.tan(radians) ** 2
print(result)

input("Нажмите Enter, чтобы выйти")
