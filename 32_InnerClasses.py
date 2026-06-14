# 1. Створити клас Book, а всередині нього клас Page.
class Book:
    class Page:
        pass

# 2. Створити об'єкт вкладеного класу Page напряму.
p = Book.Page()

# 3. У __init__ зовнішнього класу створити екземпляр внутрішнього.
class Book2:
    class Page: pass
    def __init__(self):
        self.page = self.Page()

# 4. Створити клас Config всередині App для групування налаштувань.
class App:
    class Config:
        timeout = 10
    def __init__(self):
        self.config = self.Config()

# 5. Викликати метод внутрішнього об'єкта через зовнішній.
# my_app.config.load()

# 6. Зробити вкладений клас приватним (додати __).
class Outer:
    class __Inner:
        pass

# 7. Успадкувати новий клас від вкладеного класу.
class MyPage(Book.Page):
    pass

# 8. Створити вкладений клас Enum для статусів.
from enum import Enum
class Task:
    class Status(Enum):
        DONE = 1

# 9. Передати self зовнішнього класу в __init__ внутрішнього (щоб був доступ).
class OuterRef:
    def __init__(self):
        self.inner = self.Inner(self)
        
    class Inner:
        def __init__(self, outer_ref):
            self.outer_ref = outer_ref

        # 10. Звернутися до методу зовнішнього класу з внутрішнього (маючи посилання).
        def call_outer(self):
            # self.outer_ref.print_info()
            pass