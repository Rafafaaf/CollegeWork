SEATS_PER_COMPARTMENT = 4

seat = int(input("Введите номер места (от 1 до 36): "))
compartment = (seat - 1) // SEATS_PER_COMPARTMENT + 1
print(compartment)

input("Нажмите Enter, чтобы выйти")
