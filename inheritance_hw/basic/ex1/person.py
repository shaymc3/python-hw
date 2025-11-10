class Person:

    def __init__(self,name,email):
        self.__email = email
        self.__name = name

    def __repr__(self):
        return f"Person: name: {self.__name}, Email: {self.__email}"

    def print_info(self):
        print(f"Name: {self.__name}, Email: {self.__email}")


