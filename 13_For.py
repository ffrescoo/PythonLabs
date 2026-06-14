# 1. Вивести кожен елемент списку [1, 2, 3].
for i in [1, 2, 3]:
    print(i)

# 2. Вивести кожну літеру слова "Код".
for c in "Код":
    print(c)

# 3. Вивести числа від 0 до 9.
for i in range(10):
    print(i)

# 4. Отримати індекс та значення під час перебору списку.
for i, v in enumerate(["A", "B"]):
    pass

# 5. Пройтися одночасно по двох списках l1 та l2.
l1 = [1, 2]; l2 = [3, 4]
for a, b in zip(l1, l2):
    pass

# 6. Перебрати всі ключі словника d.
d = {"a": 1, "b": 2}
for k in d.keys():
    pass

# 7. Перебрати пари (ключ, значення) у словнику.
for k, v in d.items():
    pass

# 8. Створити список квадратів чисел через list comprehension.
sq = [x**2 for x in range(5)]

# 9. Вийти з циклу for, якщо знайдено число 0.
nums = [1, 2, 0, 4]
for x in nums:
    if x == 0:
        break

# 10. Пропустити виведення від'ємних чисел у циклі for.
nums = [1, -2, 3]
for x in nums:
    if x < 0:
        continue
    print(x)