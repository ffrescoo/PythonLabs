# 1. Створити клас User з методом ініціалізації.
class User:
    def __init__(self):
        pass

# 2. Додати параметр name в __init__ та зберегти його.
class User2:
    def __init__(self, name):
        self.name = name

# 3. Створити об'єкт класу, передавши ім'я "Іван".
u = User2("Іван")

# 4. Зробити параметр віку в __init__ необов'язковим (за замовчуванням 18).
class User3:
    def __init__(self, age=18):
        self.age = age

# 5. Ініціалізувати одразу три атрибути: x, y, z.
class Point:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z

# 6. Додати print всередині __init__, щоб знати, коли об'єкт створено.
class Logger:
    def __init__(self):
        print("Створено!")

# 7. Викликати __init__ батьківського класу всередині нащадка.
class Child(User):
    def __init__(self):
        super().__init__()

# 8. Перевірити, що переданий вік > 0 під час створення об'єкта.
class AgeBox:
    def __init__(self, a):
        assert a > 0
        self.a = a

# 9. Ініціалізувати приватний атрибут балансу __balance нулем.
class Bank:
    def __init__(self):
        self.__balance = 0

# 10. Зберегти посилання на інший об'єкт під час ініціалізації.
class Connection:
    def __init__(self, db):
        self.db = db