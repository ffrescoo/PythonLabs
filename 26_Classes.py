# 1. Створити порожній клас Car.
class Car:
    pass

# 2. Створити об'єкт my_car на основі класу Car.
my_car = Car()

# 3. Створити атрибут класу wheels = 4.
class Car:
    wheels = 4

# 4. Звернутися до атрибута wheels через клас.
print(Car.wheels)

# 5. Динамічно додати об'єкту my_car колір "Червоний".
my_car.color = "Червоний"

# 6. Написати метод beep, що друкує "Бі-бі".
class Car:
    def beep(self):
        print("Бі-бі")

# 7. Викликати метод beep у створеного об'єкта.
my_car = Car()
my_car.beep()

# 8. Перевірити, чи об'єкт my_car належить до класу Car.
is_car = isinstance(my_car, Car)

# 9. Отримати ім'я класу, до якого належить об'єкт.
name = my_car.__class__.__name__

# 10. Видалити атрибут color у об'єкта my_car.
my_car.color = "Червоний"
del my_car.color