class Animal:
    def eat(self):
        pass

# 1. Створити клас Dog, що успадковує клас Animal.
class Dog(Animal):
    pass

# 2. Викликати успадкований метод eat() у об'єкта Dog.
Dog().eat()

# 3. Перевизначити метод speak() у дочірньому класі.
class Dog(Animal):
    def speak(self):
        print("Гав")

# 4. Додати повністю новий метод fetch() у клас Dog.
class Dog(Animal):
    def fetch(self):
        pass

# 5. Всередині методу eat дочірнього класу викликати eat батьківського.
class Cat(Animal):
    def eat(self):
        super().eat()

class A: pass
class B: pass

# 6. Створити клас C, що успадковується від двох класів A та B.
class C(A, B):
    pass

# 7. Перевірити, чи є клас Dog нащадком Animal.
b = issubclass(Dog, Animal)

# 8. Переглянути порядок вирішення методів (MRO) для класу Dog.
print(Dog.mro())

# 9. Успадкувати клас від вбудованого списку list.
class MyList(list):
    pass

# 10. Перевизначити __init__, але передати name до батька.
class Puppy(Dog):
    def __init__(self, name):
        super().__init__(name)