class Author:
    def __init__(self,name,address):
        self.__name = name
        self.__address = address

    def __str__(self):
        return f"Author name: {self.__name}, Address: {self.__address}"

    @property
    def name(self):
        return self.__name




