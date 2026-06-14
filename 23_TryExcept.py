# 1. Створити блок try, що ловить ділення на нуль.
try:
    1 / 0
except ZeroDivisionError:
    pass

# 2. Перехопити взагалі будь-яку помилку (Exception).
try:
    x = y  # y не визначена
except Exception:
    pass

# 3. Додати блок finally, що виводить "Кінець".
try:
    pass
finally:
    print("Кінець")

# 4. Додати блок else, якщо помилок не було.
try:
    pass
except:
    pass
else:
    print("Ок")

# 5. Штучно викликати помилку ValueError.
# raise ValueError("Помилка значення")

# 6. Перехопити помилку та зберегти її опис у змінну e.
try:
    1 / 0
except ZeroDivisionError as e:
    print(e)

# 7. В одному except перехопити і TypeError, і ValueError.
try:
    pass
except (TypeError, ValueError):
    pass

# 8. Використати assert для перевірки, що x > 0.
x = 5
assert x > 0, "x має бути додатним"

# 9. Створити власний клас винятку MyError.
class MyError(Exception):
    pass

# 10. Проігнорувати помилку (написати pass в except).
try:
    int("a")
except:
    pass