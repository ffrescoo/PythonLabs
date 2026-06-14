# 1. Створити функцію, що викликає sound() у будь-якого переданого об'єкта.
def play(obj):
    obj.sound()

class Circle:
    def draw(self): pass
class Square:
    def draw(self): pass

# 2. Перебрати в циклі масив різних об'єктів і викликати в кожного draw().
for item in [Circle(), Square()]:
    item.draw()

# 3. Використати вбудовану поліморфну функцію len для рядка.
print(len("рядок"))

# 4. Використати ту ж поліморфну функцію len для списку.
print(len([1, 2, 3]))

# 5. Перевизначити магічний метод додавання __add__ для свого класу.
class Point:
    def __init__(self, x): self.x = x
    def __add__(self, other):
        return self.x + other.x

# 6. Перевизначити строкове подання __str__ для свого класу.
class Model:
    def __str__(self):
        return "Мій об'єкт"

# 7. Імпортувати ABC для створення абстрактного класу.
from abc import ABC, abstractmethod

# 8. Створити абстрактний метод area, який нащадки зобов'язані реалізувати.
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

# 9. Реалізувати метод area в класі Circle.
class RealCircle(Shape):
    def area(self):
        return 3.14

# 10. Перевизначити метод порівняння __eq__ (перевантаження оператора ==).
class Item:
    def __init__(self, id): self.id = id
    def __eq__(self, other):
        return self.id == other.id