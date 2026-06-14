import os

# 1. Відкрити файл test.txt для читання.
f = open("test.txt", "r")

# 2. Прочитати весь вміст відкритого файлу у змінну.
data = f.read()

# 3. Обов'язково закрити файл після ручного відкриття.
f.close()

# 4. Відкрити файл через with (закриється автоматично).
with open("test.txt") as f:
     pass

# 5. Відкрити файл для перезапису (режим "w").
with open("test.txt", "w") as f:
     f.write("Текст")

# 6. Відкрити файл для дозапису в самий кінець (режим "a").
with open("test.txt", "a") as f:
     f.write("Кінець")

# 7. Прочитати файл порядково у вигляді списку.
with open("test.txt") as f:
     lines = f.readlines()

# 8. Прочитати великий файл циклом for по рядках (оптимально).
with open("test.txt") as f:
     for line in f:
         print(line)

# 9. Перевірити, чи існує файл data.txt, перед читанням.
exists = os.path.exists("data.txt")

# 10. Видалити файл old.txt.
if os.path.exists("old.txt"):
    os.remove("old.txt")