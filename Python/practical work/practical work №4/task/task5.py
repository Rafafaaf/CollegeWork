total_minutes = int(input("Введите количество минут: "))
hours = total_minutes // 60
minutes = total_minutes % 60

print(total_minutes, "минуты - это", hours, "час", minutes, "минут.")

input("Нажмите Enter, чтобы выйти")
