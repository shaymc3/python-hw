class Person:
    def __init__(self,name,email,phone):
        self.__phone = phone
        self.__email = email
        self.__name = name

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        self.__email = value

    def print_name(self):
        print(self.__name)