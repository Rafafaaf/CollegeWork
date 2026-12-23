try:
    num1 = int(input("Введите первое число: "))
    num2 = int(input("Введите второе число: "))
    print("Сумма:", num1 + num2)
except ValueError:
    print("Ошибка: нужно вводить только целые числа!")
