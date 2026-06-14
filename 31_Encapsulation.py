class Account:
    def __init__(self):
        # 1. Створити відкритий (публічний) атрибут title.
        self.title = "Публічний"
        
        # 2. Створити захищений (protected) атрибут _name.
        self._name = "Захищений"
        
        # 3. Створити повністю приватний (private) атрибут __password.
        self.__password = "123"
        self._balance = 0

    # 4. Написати метод-геттер, щоб безпечно читати __password.
    def get_password(self):
        return self.__password

    # 5. Написати метод-сеттер для оновлення пароля.
    def set_password(self, p):
        self.__password = p

    # 6. Створити приватний метод __calc().
    def __calc(self):
        pass

    # 7. Створити властивість (property) balance для читання атрибута _balance.
    @property
    def balance(self):
        return self._balance

    # 8. Створити сеттер для властивості balance.
    # 10. Заборонити прямий запис, піднявши помилку в сеттері.
    @balance.setter
    def balance(self, val):
        if val < 0:
            raise ValueError()
        self._balance = val

# 9. Звернутися до приватного атрибута __password класу Account ззовні (Name Mangling).
acc = Account()
pwd = acc._Account__password