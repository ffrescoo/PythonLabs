# 1. Імпортувати модуль os.
import os

# 2. Імпортувати конкретну функцію randint з random.
from random import randint

# 3. Імпортувати модуль datetime під коротким іменем dt.
import datetime as dt

# 4. Викликати функцію system з імпортованого модуля os.
# os.system("clear")

# 5. Імпортувати всі функції з math (через зірочку).
from math import *

# 6. Перевірити, чи поточний файл запущено як головний.
if __name__ == "__main__":
    pass

# 7. Отримати список всіх імен всередині модуля sys.
import sys
names = dir(sys)

# 8. Отримати шлях пошуку модулів Python.
paths = sys.path

# 9. Імпортувати модуль json і одразу перевірити версію (якщо є).
import json
v = json.__version__

# 10. Створити псевдонім для імпортованої функції.
from math import sqrt as root