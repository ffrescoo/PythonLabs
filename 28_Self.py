class Demo:
    # 1. Написати метод класу get_name, передавши self.
    def get_name(self):
        pass

    # 2. Через self зберегти нове значення в атрибут name.
    def set_name(self):
        self.name = "Нове"

    # 3. Повернути атрибут name через self.
    def return_name(self):
        return self.name

    # 4. Викликати інший метод класу calc() через self.
    def do_calc(self):
        self.calc()
        
    def calc(self):
        pass

    # 5. Повернути self з методу, щоб зробити ланцюжок викликів.
    def do_it(self):
        return self

    # 6. Через self звернутися до атрибута самого класу wheels.
    wheels = 4
    def get_wheels(self):
        return self.__class__.wheels

    # 7. Порівняти self.id з other.id в методі порівняння.
    def __eq__(self, other):
        return self.id == other.id

    # 8. Створити статичний метод (в якому НЕ потрібен self).
    @staticmethod
    def info():
        pass

    # 9. Створити метод класу (в якому замість self використовується cls).
    @classmethod
    def cls_info(cls):
        pass

# 10. Передати об'єкт (тобто self) як аргумент до зовнішньої функції.
def external_func(obj): pass
class Runner:
    def run(self):
        external_func(self)