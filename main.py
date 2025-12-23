salary = float(input("Введіть розмір зарплати (грн): "))
experience = int(input("Введіть стаж (кількість років): "))

if experience < 0 or experience > 70:
    print("\033[31mПомилка: некоректний стаж\033[0m")
    exit()

bonus_percent = 0

if 2 <= experience < 5:
    bonus_percent = 2
elif 5 <= experience < 10:
    bonus_percent = 5

bonus_money = salary * bonus_percent / 100
total = salary + bonus_money

print(f"\nЗарплата: \033[34m{salary}\033[0m грн. Стаж: \033[34m{experience}\033[0m роки.")
print(f"Надбавка (%): \033[32m{bonus_percent}%\033[0m")
print(f"Надбавка (грн): \033[32m{bonus_money:.0f}\033[0m грн")
print(f"Всього: \033[31m{total:.0f}\033[0m грн")
