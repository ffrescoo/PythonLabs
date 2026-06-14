# 1. Створити змінну val зі значенням відсутності.
val = None

# 2. Перевірити, чи змінна x є None (через is).
x = None
if x is None:
    pass

# 3. Перевірити, чи змінна x НЕ дорівнює None.
if x is not None:
    pass

# 4. Написати функцію, що за замовчуванням приймає None.
def func(data=None):
    pass

# 5. Явно повернути None з функції.
def return_none():
    return None

# 6. Створити список з 5 елементів None.
lst = [None] * 5

# 7. Перевірити, якого типу є об'єкт None.
t = type(None)

# 8. Вивести None на екран.
print(None)

# 9. Очистити посилання на об'єкт у змінній, привласнивши None.
my_obj = "Дані"
my_obj = None

# 10. Профільтрувати список lst, видаливши всі None.
lst = [1, None, 2, None]
clean = [x for x in lst if x is not None]